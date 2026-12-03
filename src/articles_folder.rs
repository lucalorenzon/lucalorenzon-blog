//! Finds the articles by reading the articles' folder when the build runs, instead of a list
//! written in the code (why: `docs/board/cards/find-articles-in-content-folder.md`).
//!
//! The folder is named by the environment variable [`VARIABLE`], as the build's other inputs
//! are (`CONTENT_DATES_FILE`, `BLOCKED_ROBOTS_FILE`). One difference: a missing folder is
//! never tolerated, not even on the author's machine. Once the folder is fetched from another
//! repository, a wrong publication could empty it, and a site with no articles would be built
//! and published with nothing to tell.

use crate::article_page::ArticleFile;
use std::{fs, io, path::Path};

/// The environment variable that names the articles' folder.
pub const VARIABLE: &str = "ARTICLES_FOLDER";

/// Why the articles' folder could not be read.
#[derive(Debug, thiserror::Error)]
pub enum ArticlesFolderError {
    #[error("{variable} is not set")]
    NotSet { variable: &'static str },
    #[error("the articles' folder `{folder}` does not exist")]
    Missing { folder: String },
    #[error("the articles' folder `{folder}` is not a folder")]
    NotAFolder { folder: String },
    #[error("the articles' folder `{folder}` holds no `.md` file")]
    Empty { folder: String },
    #[error("cannot read `{path}`: {reason}")]
    Unreadable { path: String, reason: io::Error },
}

/// An entry of the folder that is not a `.md` file: a file with another extension (`.MD`
/// too), or a folder. It is not read and the build goes on; it may be a misspelt article.
#[derive(Debug, Clone, PartialEq, Eq, thiserror::Error)]
#[error("`{path}` is not a `.md` file")]
pub struct NotAnArticle {
    pub path: String,
}

/// An entry of the folder, as the listing shows it.
#[derive(Debug, Clone, PartialEq, Eq)]
pub struct Entry {
    pub name: String,
    pub is_file: bool,
}

/// What the build finds in the folder.
#[derive(Debug)]
pub struct Found {
    /// The article files, in the order of their names.
    pub files: Vec<ArticleFile>,
    /// What else the folder holds, in the order of the names.
    pub not_articles: Vec<NotAnArticle>,
}

/// The file names that are articles, and the entries that are not. Pure: the order of the
/// listing does not matter, the result is sorted by name, so the build does not depend on how
/// the file system lists a folder. A `.md` that is a folder is not an article; a file named
/// only `.md` has no name to make an address from, so it is not one either. Nothing here
/// enters a subfolder.
pub fn sort_entries(folder: &str, entries: &[Entry]) -> (Vec<String>, Vec<NotAnArticle>) {
    let mut names = Vec::new();
    let mut others = Vec::new();
    for entry in entries {
        let is_article = entry.is_file
            && entry
                .name
                .strip_suffix(".md")
                .is_some_and(|s| !s.is_empty());
        if is_article {
            names.push(entry.name.clone());
        } else {
            others.push(entry.name.clone());
        }
    }
    names.sort();
    others.sort();
    let not_articles = others
        .into_iter()
        .map(|name| NotAnArticle {
            path: join(folder, &name),
        })
        .collect();
    (names, not_articles)
}

fn join(folder: &str, name: &str) -> String {
    format!("{}/{name}", folder.trim_end_matches('/'))
}

/// The articles of the folder the variable's value names. `None` or empty means not set.
pub fn read_from_variable(value: Option<String>) -> Result<Found, ArticlesFolderError> {
    match value {
        Some(folder) if !folder.is_empty() => read(&folder),
        _ => Err(ArticlesFolderError::NotSet { variable: VARIABLE }),
    }
}

/// Reads the folder: the pages' sources are named from the folder as given.
pub fn read(folder: &str) -> Result<Found, ArticlesFolderError> {
    read_shown_as(Path::new(folder), folder)
}

/// Reads `folder`, but names the files as if it were `shown_as`: the sitemap's dates are
/// looked up by the file's path relative to the repository, and the tests read the real
/// articles from the manifest folder.
pub fn read_shown_as(folder: &Path, shown_as: &str) -> Result<Found, ArticlesFolderError> {
    if !folder.exists() {
        return Err(ArticlesFolderError::Missing {
            folder: shown_as.to_owned(),
        });
    }
    if !folder.is_dir() {
        return Err(ArticlesFolderError::NotAFolder {
            folder: shown_as.to_owned(),
        });
    }
    let unreadable = |path: &str| {
        let path = path.to_owned();
        move |reason| ArticlesFolderError::Unreadable { path, reason }
    };
    let mut entries = Vec::new();
    for entry in fs::read_dir(folder).map_err(unreadable(shown_as))? {
        let entry = entry.map_err(unreadable(shown_as))?;
        let path = entry.path();
        match entry.file_name().into_string() {
            // `is_file` follows links, so a link to a file is a file.
            Ok(name) => entries.push(Entry {
                name,
                is_file: path.is_file(),
            }),
            // A name that is not text cannot make an address: it is reported as it can be.
            Err(name) => entries.push(Entry {
                name: name.to_string_lossy().into_owned(),
                is_file: false,
            }),
        }
    }
    let (names, not_articles) = sort_entries(shown_as, &entries);
    if names.is_empty() {
        return Err(ArticlesFolderError::Empty {
            folder: shown_as.to_owned(),
        });
    }
    let mut files = Vec::new();
    for name in names {
        let source = join(shown_as, &name);
        let text = fs::read_to_string(folder.join(&name)).map_err(unreadable(&source))?;
        let stem = name.strip_suffix(".md").unwrap_or(&name);
        files.push(ArticleFile::new(
            format!("articles/{stem}.html"),
            source,
            text,
        ));
    }
    Ok(Found {
        files,
        not_articles,
    })
}

#[cfg(test)]
mod tests {
    use super::*;
    use std::path::PathBuf;

    /// A folder of its own in the temporary folder, emptied first and removed when dropped.
    struct Temp(PathBuf);

    impl Temp {
        fn new(name: &str) -> Self {
            let path = std::env::temp_dir().join(format!(
                "lucalorenzon-blog-articles-folder-{}-{name}",
                std::process::id()
            ));
            let _ = fs::remove_dir_all(&path);
            fs::create_dir_all(&path).unwrap();
            Self(path)
        }

        fn shown(&self) -> String {
            self.0.to_string_lossy().into_owned()
        }

        fn write(&self, name: &str, text: &str) {
            fs::write(self.0.join(name), text).unwrap();
        }
    }

    impl Drop for Temp {
        fn drop(&mut self) {
            let _ = fs::remove_dir_all(&self.0);
        }
    }

    const ARTICLE: &str =
        "---\ntitle: A title\ndescription: A description.\ndate: 2026-01-02\n---\n\nText.\n";

    fn entry(name: &str, is_file: bool) -> Entry {
        Entry {
            name: name.to_owned(),
            is_file,
        }
    }

    #[test]
    fn the_listing_is_sorted_by_name_whatever_its_order() {
        let (names, _) = sort_entries(
            "f",
            &[
                entry("b.md", true),
                entry("c.md", true),
                entry("a.md", true),
            ],
        );
        assert_eq!(names, ["a.md", "b.md", "c.md"]);
    }

    #[test]
    fn only_a_file_ending_in_lowercase_md_is_an_article() {
        let (names, others) = sort_entries(
            "f/",
            &[
                entry("a.md", true),
                entry("B.MD", true),
                entry("c.txt", true),
                entry("d", true),
                entry("e.md", false),
                entry(".md", true),
            ],
        );
        assert_eq!(names, ["a.md"]);
        let paths: Vec<&str> = others.iter().map(|o| o.path.as_str()).collect();
        assert_eq!(paths, ["f/.md", "f/B.MD", "f/c.txt", "f/d", "f/e.md"]);
    }

    #[test]
    fn a_not_an_article_message_names_the_entry() {
        let problem = NotAnArticle {
            path: "content/articles/notes.txt".to_owned(),
        };
        assert_eq!(
            problem.to_string(),
            "`content/articles/notes.txt` is not a `.md` file"
        );
    }

    #[test]
    fn an_unset_variable_stops_and_names_the_variable() {
        for value in [None, Some(String::new())] {
            let error = read_from_variable(value).unwrap_err();
            assert_eq!(error.to_string(), "ARTICLES_FOLDER is not set");
        }
    }

    #[test]
    fn a_missing_folder_stops_and_names_the_folder() {
        let temp = Temp::new("missing");
        let folder = format!("{}/nothing-here", temp.shown());
        let error = read(&folder).unwrap_err();
        assert_eq!(
            error.to_string(),
            format!("the articles' folder `{folder}` does not exist")
        );
    }

    #[test]
    fn a_file_where_the_folder_should_be_is_not_a_folder() {
        let temp = Temp::new("file-not-folder");
        temp.write("a.md", ARTICLE);
        let path = format!("{}/a.md", temp.shown());
        let error = read(&path).unwrap_err();
        assert!(matches!(error, ArticlesFolderError::NotAFolder { .. }));
        assert_eq!(
            error.to_string(),
            format!("the articles' folder `{path}` is not a folder")
        );
    }

    #[test]
    fn an_empty_folder_stops_and_names_the_folder() {
        let temp = Temp::new("empty");
        let error = read(&temp.shown()).unwrap_err();
        assert_eq!(
            error.to_string(),
            format!(
                "the articles' folder `{}` holds no `.md` file",
                temp.shown()
            )
        );
    }

    #[test]
    fn a_folder_with_only_other_entries_counts_as_empty() {
        let temp = Temp::new("only-others");
        temp.write("notes.txt", "x");
        temp.write("UPPER.MD", ARTICLE);
        fs::create_dir(temp.0.join("sub")).unwrap();
        assert!(matches!(
            read(&temp.shown()),
            Err(ArticlesFolderError::Empty { .. })
        ));
    }

    #[test]
    fn a_md_file_gives_its_page_from_its_name_and_its_source_from_its_path() {
        let temp = Temp::new("one");
        temp.write("my-article.md", ARTICLE);
        let found = read(&temp.shown()).unwrap();
        assert_eq!(found.files.len(), 1);
        assert_eq!(found.files[0].address, "articles/my-article.html");
        assert_eq!(
            found.files[0].source,
            format!("{}/my-article.md", temp.shown())
        );
        assert!(found.not_articles.is_empty());
    }

    #[test]
    fn a_trailing_slash_does_not_double_in_the_source() {
        let temp = Temp::new("slash");
        temp.write("a.md", ARTICLE);
        let found = read(&format!("{}/", temp.shown())).unwrap();
        assert_eq!(found.files[0].source, format!("{}/a.md", temp.shown()));
    }

    #[test]
    fn a_file_with_another_extension_and_a_subfolder_are_reported_and_the_rest_is_read() {
        let temp = Temp::new("others");
        temp.write("a.md", ARTICLE);
        temp.write("b.md", ARTICLE);
        temp.write("image.png", "x");
        temp.write("OLD.MD", ARTICLE);
        fs::create_dir(temp.0.join("an-article-folder")).unwrap();
        temp.write("an-article-folder/index.md", ARTICLE);
        let found = read(&temp.shown()).unwrap();
        let addresses: Vec<&str> = found.files.iter().map(|f| f.address).collect();
        assert_eq!(addresses, ["articles/a.html", "articles/b.html"]);
        let reported: Vec<String> = found.not_articles.iter().map(ToString::to_string).collect();
        let folder = temp.shown();
        assert_eq!(
            reported,
            [
                format!("`{folder}/OLD.MD` is not a `.md` file"),
                format!("`{folder}/an-article-folder` is not a `.md` file"),
                format!("`{folder}/image.png` is not a `.md` file"),
            ]
        );
    }

    #[test]
    fn a_new_md_file_gives_its_page_and_its_sitemap_entry_with_no_change_of_code() {
        let temp = Temp::new("new-article");
        temp.write("first.md", ARTICLE);
        temp.write("second.md", ARTICLE);
        temp.write("third.md", ARTICLE);
        let found = read(&temp.shown()).unwrap();
        let loaded = crate::article_page::load_articles(&found.files);
        assert!(loaded.problems.is_none());
        let site = crate::site_address::SiteAddress::parse("https://example.org/").unwrap();
        let pages =
            crate::sitemap::pages(&site, &loaded.articles, &crate::style_guide::fonts::real())
                .unwrap();
        for name in ["first", "second", "third"] {
            let file = format!("articles/{name}.html");
            assert!(pages.iter().any(|page| page.file == file), "{file}");
        }
        let xml = crate::sitemap::build_sitemap(&pages, &site, None).xml;
        assert!(xml.contains("<loc>https://example.org/articles/third.html</loc>"));
    }

    #[test]
    fn a_md_with_a_wrong_front_matter_is_a_problem_of_the_article_not_of_the_folder() {
        let temp = Temp::new("wrong-front-matter");
        temp.write("good.md", ARTICLE);
        temp.write("bad.md", "no front matter\n");
        let found = read(&temp.shown()).unwrap();
        assert_eq!(found.files.len(), 2);
        let loaded = crate::article_page::load_articles(&found.files);
        assert_eq!(loaded.articles.len(), 1);
        let problems = loaded.problems.unwrap();
        assert_eq!(problems.0.len(), 1);
        assert_eq!(
            problems.0[0].to_string(),
            format!(
                "{}/bad.md: the file does not start with a front matter (a line `---`)",
                temp.shown()
            )
        );
    }

    #[test]
    fn the_real_articles_folder_has_articles() {
        let root = Path::new(env!("CARGO_MANIFEST_DIR"));
        let found = read_shown_as(&root.join("content/articles"), "content/articles").unwrap();
        assert!(!found.files.is_empty());
        assert!(found.not_articles.is_empty());
    }
}
