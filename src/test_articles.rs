//! Fictitious articles for the unit tests. They exist only in memory: each test composes the one
//! it needs from the components below, and the article goes through the same loading path as a
//! real one (an [`ArticleFile`], then [`load_articles`]), so the front matter is read too. The
//! tests of the other pages therefore do not depend on the real articles, which live in another
//! repository.

use crate::article_page::{Article, ArticleFile, load_articles};

/// A piece of an article's body, in the Markdown the real articles use.
#[derive(Clone, Copy, Debug)]
pub enum Component {
    /// A level-2 heading, `## A section`.
    Heading,
    /// A table with a header row and two rows.
    Table,
    /// A fenced code block with a language.
    CodeBlock,
    /// A link to another article, by its relative `.html` address. The article is named with
    /// [`TestArticle::linking_to`].
    LinkToArticle,
    /// The closing licence note: the text after a thematic break.
    LicenceNote,
}

/// A test article under composition. Starts with a title, a description and a date; `with` adds
/// the components, in order.
#[derive(Clone, Debug)]
pub struct TestArticle {
    name: String,
    title: String,
    description: String,
    date: String,
    other: String,
    components: Vec<Component>,
    raw_text: Option<String>,
}

impl TestArticle {
    /// An article whose file is (as a made-up path) `content/articles/<name>.md` and whose page is
    /// `articles/<name>.html`.
    pub fn new(name: &str) -> Self {
        Self {
            name: name.to_owned(),
            title: format!("Title of {name}"),
            description: format!("Description of {name}."),
            date: "2024-01-15".to_owned(),
            other: "another-article".to_owned(),
            components: Vec::new(),
            raw_text: None,
        }
    }

    pub fn title(mut self, title: &str) -> Self {
        self.title = title.to_owned();
        self
    }

    pub fn description(mut self, description: &str) -> Self {
        self.description = description.to_owned();
        self
    }

    /// In the strict form `YYYY-MM-DD`.
    pub fn date(mut self, date: &str) -> Self {
        self.date = date.to_owned();
        self
    }

    /// The article a [`Component::LinkToArticle`] points to, named as its file is.
    pub fn linking_to(mut self, name: &str) -> Self {
        self.other = name.to_owned();
        self
    }

    pub fn with(mut self, component: Component) -> Self {
        self.components.push(component);
        self
    }

    /// A text of its own, put after the front matter in place of the first paragraph and the
    /// components: for the tests of what the text may hold, bad texts included.
    pub fn with_raw_text(mut self, text: &str) -> Self {
        self.raw_text = Some(text.to_owned());
        self
    }

    /// The whole Markdown file: the front matter, then the components.
    pub fn markdown(&self) -> String {
        let mut text = format!(
            "---\ntitle: {:?}\ndescription: {:?}\ndate: {}\n---\n",
            self.title, self.description, self.date
        );
        if let Some(raw) = &self.raw_text {
            text.push_str(raw);
            return text;
        }
        text.push_str("\nThe first paragraph.\n");
        for component in &self.components {
            text.push('\n');
            text.push_str(&match component {
                Component::Heading => "## A section\n".to_owned(),
                Component::Table => {
                    "| Operation | Event |\n|---|---|\n| Created | CREATE |\n| Removed | REMOVE |\n"
                        .to_owned()
                }
                Component::CodeBlock => "```sql\nSELECT 1;\n```\n".to_owned(),
                Component::LinkToArticle => {
                    format!("See [the other article]({}.html).\n", self.other)
                }
                Component::LicenceNote => "---\n\nThe closing licence note.\n".to_owned(),
            });
        }
        text
    }

    /// The article's file, as the folder's reading gives it.
    pub fn file(&self) -> ArticleFile {
        ArticleFile::new(
            format!("articles/{}.html", self.name),
            format!("content/articles/{}.md", self.name),
            self.markdown(),
        )
    }

    /// The article, read as the build reads a real one.
    pub fn build(&self) -> Article {
        let file = self.file();
        let loaded = load_articles(&[file]);
        assert!(loaded.problems.is_none(), "{:?}", loaded.problems);
        loaded.articles.into_iter().next().unwrap()
    }
}

/// An article with every component, linking to `other`.
pub fn full_article(name: &str, other: &str) -> Article {
    TestArticle::new(name)
        .linking_to(other)
        .with(Component::Heading)
        .with(Component::Table)
        .with(Component::CodeBlock)
        .with(Component::LinkToArticle)
        .with(Component::LicenceNote)
        .build()
}

/// Two articles with different dates, `second-test-article` the newer, each linking to the
/// other: what the tests of the pages that list articles use.
pub fn two_articles() -> Vec<Article> {
    vec![
        full_article("first-test-article", "second-test-article"),
        TestArticle::new("second-test-article")
            .date("2024-03-20")
            .linking_to("first-test-article")
            .with(Component::Heading)
            .with(Component::LinkToArticle)
            .build(),
    ]
}
