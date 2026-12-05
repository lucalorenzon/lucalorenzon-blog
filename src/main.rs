mod about_page;
mod article_page;
mod articles_folder;
mod curriculum_page;
mod home_page;
mod icons;
mod licence_page;
mod literata_widths;
mod markdown;
mod not_found_page;
mod page_frame;
mod robots_txt;
mod site_address;
mod sitemap;
mod style_guide;
mod table_widths;
#[cfg(test)]
mod test_articles;

use site_address::SiteAddress;
use std::{
    env, fs,
    path::{Path, PathBuf},
    process::ExitCode,
};

/// The site's full address when `SITE_ADDRESS` is not set (ADR-002).
const DEFAULT_SITE_ADDRESS: &str = "https://www.lucalorenzon.com/";

/// Why a generated input, named by an environment variable, could not be had.
#[derive(Debug, thiserror::Error)]
enum InputError {
    #[error("{variable} is not set")]
    NotSet { variable: &'static str },
    #[error("cannot read `{path}`: {reason}")]
    Unreadable {
        path: String,
        reason: std::io::Error,
    },
}

/// The text of the file the environment variable points to. Unset or empty means not set.
fn read_input(variable: &'static str) -> Result<String, InputError> {
    match env::var(variable) {
        Ok(path) if !path.is_empty() => {
            fs::read_to_string(&path).map_err(|reason| InputError::Unreadable { path, reason })
        }
        _ => Err(InputError::NotSet { variable }),
    }
}

#[derive(Debug, thiserror::Error)]
#[error("no blocked robots list: {0}")]
struct MissingBlockedRobots(InputError);

#[derive(Debug, thiserror::Error)]
#[error("no content dates: {0}")]
struct MissingContentDates(InputError);

/// What the build does with a problem it can live with. In the pipeline (`is_ci`) what is
/// built is what gets published, so the problem stops the build; anywhere else the build goes
/// on.
fn tolerate<E>(problem: E, is_ci: bool) -> Result<E, E> {
    if is_ci { Err(problem) } else { Ok(problem) }
}

/// A warning: the problem, then what the build does instead.
fn warning(problem: &impl std::fmt::Display, instead: &str) -> String {
    format!("{problem}; {instead}")
}

/// The list of the articles left out, shown at the end of the build.
fn skipped_summary(skipped: &article_page::ArticleProblems) -> String {
    format!(
        "{} article(s) skipped, not in the site:\n{}",
        skipped.0.len(),
        skipped.list()
    )
}

/// Why the build stopped.
#[derive(Debug, thiserror::Error)]
enum BuildError {
    #[error("SITE_ADDRESS: {0}")]
    SiteAddress(#[from] site_address::InvalidSiteAddress),
    #[error(transparent)]
    ArticlesFolder(#[from] articles_folder::ArticlesFolderError),
    #[error(transparent)]
    Articles(#[from] article_page::ArticleProblems),
    #[error(transparent)]
    ContentDates(#[from] MissingContentDates),
    #[error(transparent)]
    MalformedDateLine(#[from] sitemap::MalformedDateLine),
    #[error(transparent)]
    MissingDates(#[from] sitemap::MissingDates),
    #[error(transparent)]
    BlockedRobots(#[from] MissingBlockedRobots),
    #[error(transparent)]
    MalformedRobotLine(#[from] robots_txt::MalformedRobotLine),
    #[error(transparent)]
    Colours(#[from] style_guide::colours::ContrastTooLow),
    #[error(transparent)]
    Fonts(#[from] style_guide::fonts::FontsError),
    #[error(transparent)]
    Breakpoints(#[from] style_guide::breakpoints::BreakpointsError),
    #[error("cannot read `{path}`: {reason}")]
    ReadConfiguration {
        path: String,
        reason: std::io::Error,
    },
    #[error(transparent)]
    StyleGuidePage(#[from] sitemap::PageError),
    #[error("cannot create the folder `{}`: {reason}", path.display())]
    CreateFolder {
        path: PathBuf,
        reason: std::io::Error,
    },
    #[error("cannot write `{}`: {reason}", path.display())]
    Write {
        path: PathBuf,
        reason: std::io::Error,
    },
}

fn create_folder(path: &Path) -> Result<(), BuildError> {
    fs::create_dir_all(path).map_err(|reason| BuildError::CreateFolder {
        path: path.to_path_buf(),
        reason,
    })
}

fn write_file(path: &Path, bytes: impl AsRef<[u8]>) -> Result<(), BuildError> {
    fs::write(path, bytes).map_err(|reason| BuildError::Write {
        path: path.to_path_buf(),
        reason,
    })
}

fn build() -> Result<(), BuildError> {
    let out_dir = env::args_os()
        .nth(1)
        .map_or_else(|| PathBuf::from("target/site"), PathBuf::from);

    let configured = env::var("SITE_ADDRESS").unwrap_or_default();
    let address = SiteAddress::parse(if configured.trim().is_empty() {
        DEFAULT_SITE_ADDRESS
    } else {
        &configured
    })?;

    write_colours()?;
    write_breakpoints()?;
    let fonts = write_fonts()?;
    write_icons()?;

    let is_ci = env::var("CI").is_ok_and(|value| !value.is_empty());
    // Never tolerated, in the pipeline or not: see `articles_folder`.
    let found = articles_folder::read_from_variable(env::var(articles_folder::VARIABLE).ok())?;
    for not_article in &found.not_articles {
        eprintln!(
            "warning: {}",
            warning(not_article, "it is left out of the site")
        );
    }
    let loaded = article_page::load_articles(&found.files);
    let skipped = match loaded.problems {
        Some(problems) => Some(tolerate(problems, is_ci)?),
        None => None,
    };
    for error in skipped.iter().flat_map(|problems| &problems.0) {
        eprintln!(
            "warning: {}",
            warning(error, "the article is left out of the site")
        );
    }

    create_folder(&out_dir)?;
    let pages = sitemap::pages(&address, &loaded.articles, &fonts)?;
    for page in &pages {
        let path = out_dir.join(page.file);
        if let Some(folder) = path.parent() {
            create_folder(folder)?;
        }
        write_file(&path, &page.html)?;
    }
    let dates = match read_input("CONTENT_DATES_FILE") {
        Ok(text) => Some(sitemap::ContentDates::parse(&text)?),
        Err(problem) => {
            let problem = tolerate(MissingContentDates(problem), is_ci)?;
            eprintln!(
                "warning: {}",
                warning(&problem, "the sitemap has no <lastmod>")
            );
            None
        }
    };
    let sitemap = sitemap::build_sitemap(&pages, &address, dates.as_ref());
    if let Some(missing) = sitemap.missing {
        let missing = tolerate(missing, is_ci)?;
        eprintln!(
            "warning: {}",
            warning(&missing, "written without <lastmod>")
        );
    }
    write_file(&out_dir.join(sitemap::SITEMAP_FILE), sitemap.xml)?;
    let blocked = match read_input("BLOCKED_ROBOTS_FILE") {
        Ok(text) => robots_txt::parse_blocked_robots(&text)?,
        Err(problem) => {
            let problem = tolerate(MissingBlockedRobots(problem), is_ci)?;
            eprintln!(
                "warning: {}",
                warning(&problem, "the robots.txt blocks only the training signal")
            );
            Vec::new()
        }
    };
    write_file(
        &out_dir.join(robots_txt::ROBOTS_FILE),
        robots_txt::robots_txt(&address, &blocked),
    )?;
    write_code_classes()?;
    if let Some(skipped) = &skipped {
        eprintln!("{}", skipped_summary(skipped));
    }
    Ok(())
}

/// Where the build lists the class names of the code and table components, for Tailwind
/// (style/input.css).
/// Outside the published site on purpose.
const CODE_CLASSES_FILE: &str = "target/generated/code-classes.txt";

/// Tailwind must not scan the generated HTML: words of the articles ("table", "block"...) would
/// become unrelated utilities. It scans this exact list instead.
fn write_code_classes() -> Result<(), BuildError> {
    let path = PathBuf::from(CODE_CLASSES_FILE);
    if let Some(folder) = path.parent() {
        create_folder(folder)?;
    }
    let mut list = markdown::take_generated_classes()
        .into_iter()
        .collect::<Vec<_>>()
        .join("\n");
    list.push('\n');
    write_file(&path, list)?;
    Ok(())
}

/// Where the build writes the colours, for Tailwind (style/input.css). Outside the published
/// site on purpose.
const COLOURS_FILE: &str = "target/generated/colours.css";

/// The colours are defined in `style_guide::colours`; the stylesheet imports this file. A
/// palette with an unreadable pair stops the build before anything is written.
fn write_colours() -> Result<(), BuildError> {
    style_guide::colours::check(&style_guide::colours::PALETTE)?;
    let path = PathBuf::from(COLOURS_FILE);
    if let Some(folder) = path.parent() {
        create_folder(folder)?;
    }
    write_file(
        &path,
        style_guide::colours::css(&style_guide::colours::PALETTE),
    )
}

/// Where the build writes the fonts, for Tailwind (style/input.css). Outside the published
/// site on purpose.
const FONTS_FILE: &str = "target/generated/fonts.css";

/// The fonts are described in `config/fonts.txt` and `config/fonts/`, read by
/// `style_guide::fonts`; the stylesheet imports this file. A configuration that does not hold
/// together (a font without description, a file not in its folder...) stops the build before
/// anything is written. The fonts are returned for the fonts page. The disk is read here so that the parsing can be tested without it.
fn write_fonts() -> Result<style_guide::fonts::Fonts, BuildError> {
    let roles = fs::read_to_string(style_guide::fonts::ROLES_FILE).map_err(|reason| {
        BuildError::ReadConfiguration {
            path: style_guide::fonts::ROLES_FILE.to_owned(),
            reason,
        }
    })?;
    let fonts = style_guide::fonts::load(
        &roles,
        &|folder| fs::read_to_string(style_guide::fonts::description_path(folder)).ok(),
        &|folder, file| Path::new("assets/fonts").join(folder).join(file).is_file(),
    )?;
    let path = PathBuf::from(FONTS_FILE);
    if let Some(folder) = path.parent() {
        create_folder(folder)?;
    }
    write_file(&path, style_guide::fonts::css(&fonts))?;
    Ok(fonts)
}

/// Where the build writes the breakpoints, for Tailwind (style/input.css). Outside the
/// published site on purpose.
const BREAKPOINTS_FILE: &str = "target/generated/breakpoints.css";

/// The breakpoints are written in `config/breakpoints.txt`, read by `style_guide::breakpoints`;
/// the stylesheet imports this file. A file that does not hold together stops the build before
/// anything is written.
fn write_breakpoints() -> Result<(), BuildError> {
    let text = fs::read_to_string(style_guide::breakpoints::FILE).map_err(|reason| {
        BuildError::ReadConfiguration {
            path: style_guide::breakpoints::FILE.to_owned(),
            reason,
        }
    })?;
    let breakpoints = style_guide::breakpoints::parse(&text)?;
    let path = PathBuf::from(BREAKPOINTS_FILE);
    if let Some(folder) = path.parent() {
        create_folder(folder)?;
    }
    write_file(&path, style_guide::breakpoints::css(&breakpoints))
}

/// Where the build writes the icons' drawings, for Tailwind (style/input.css). Outside the
/// published site on purpose.
const ICONS_FILE: &str = "target/generated/icons.css";

/// The icons are drawn from `icondata` by `icons`; the stylesheet imports this file.
fn write_icons() -> Result<(), BuildError> {
    let path = PathBuf::from(ICONS_FILE);
    if let Some(folder) = path.parent() {
        create_folder(folder)?;
    }
    write_file(&path, icons::css())
}

fn main() -> ExitCode {
    match build() {
        Ok(()) => ExitCode::SUCCESS,
        Err(error) => {
            eprintln!("error: {error}");
            ExitCode::FAILURE
        }
    }
}

#[cfg(test)]
mod tests {
    use super::*;

    #[test]
    fn a_problem_stops_the_build_in_the_pipeline() {
        let error = tolerate("it broke".to_owned(), true).unwrap_err();
        assert_eq!(error, "it broke");
    }

    #[test]
    fn a_problem_is_tolerated_elsewhere() {
        let problem = tolerate("it broke".to_owned(), false).unwrap();
        assert_eq!(problem, "it broke");
    }

    #[test]
    fn a_warning_is_the_problem_then_what_the_build_does_instead() {
        assert_eq!(warning(&"it broke", "going on"), "it broke; going on");
    }

    #[test]
    fn the_summary_lists_the_articles_left_out() {
        let skipped = article_page::ArticleProblems(vec![
            article_page::ArticleError {
                file: "content/articles/a.md",
                error: article_page::FrontMatterError::Missing.into(),
            },
            article_page::ArticleError {
                file: "content/articles/b.md",
                error: article_page::FrontMatterError::Unclosed.into(),
            },
        ]);
        let summary = skipped_summary(&skipped);
        assert_eq!(
            summary,
            "2 article(s) skipped, not in the site:\n  \
             - content/articles/a.md: the file does not start with a front matter (a line `---`)\n  \
             - content/articles/b.md: the front matter has no closing line `---`"
        );
    }

    #[test]
    fn an_unset_input_is_not_set() {
        // A name no other test or program uses, so the process environment is not raced.
        let error = read_input("LUCALORENZON_BLOG_TEST_UNSET_INPUT").unwrap_err();
        assert_eq!(
            error.to_string(),
            "LUCALORENZON_BLOG_TEST_UNSET_INPUT is not set"
        );
    }

    #[test]
    fn the_missing_list_error_reads_as_before() {
        let error = MissingBlockedRobots(InputError::NotSet {
            variable: "BLOCKED_ROBOTS_FILE",
        });
        assert_eq!(
            error.to_string(),
            "no blocked robots list: BLOCKED_ROBOTS_FILE is not set"
        );
    }

    #[test]
    fn the_missing_dates_error_reads_as_before() {
        let error = MissingContentDates(InputError::NotSet {
            variable: "CONTENT_DATES_FILE",
        });
        assert_eq!(
            error.to_string(),
            "no content dates: CONTENT_DATES_FILE is not set"
        );
    }

    #[test]
    fn a_folder_error_names_the_folder() {
        let error = BuildError::CreateFolder {
            path: PathBuf::from("/x/out"),
            reason: std::io::Error::new(std::io::ErrorKind::NotADirectory, "not a directory"),
        };
        assert_eq!(
            error.to_string(),
            "cannot create the folder `/x/out`: not a directory"
        );
    }

    #[test]
    fn a_write_error_names_the_file() {
        let error = BuildError::Write {
            path: PathBuf::from("/x/out/index.html"),
            reason: std::io::Error::new(std::io::ErrorKind::PermissionDenied, "denied"),
        };
        assert_eq!(
            error.to_string(),
            "cannot write `/x/out/index.html`: denied"
        );
    }

    #[test]
    fn a_site_address_error_names_the_variable() {
        let invalid = SiteAddress::parse("x").unwrap_err();
        let inner = invalid.to_string();
        let error = BuildError::from(invalid);
        assert_eq!(error.to_string(), format!("SITE_ADDRESS: {inner}"));
    }

    #[test]
    fn a_transparent_error_reads_as_its_inner_error() {
        let inner = MissingContentDates(InputError::NotSet {
            variable: "CONTENT_DATES_FILE",
        });
        let text = inner.to_string();
        assert_eq!(BuildError::from(inner).to_string(), text);
    }
}
