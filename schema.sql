DROP TABLE IF EXISTS post_tags;
DROP TABLE IF EXISTS comments;
DROP TABLE IF EXISTS tags;
DROP TABLE IF EXISTS posts;

CREATE TABLE posts (
    id             INTEGER PRIMARY KEY AUTOINCREMENT,
    title          TEXT NOT NULL,
    body           TEXT NOT NULL,
    published_date TEXT NOT NULL
);


CREATE TABLE comments (
     id             INTEGER PRIMARY KEY AUTOINCREMENT,
     post_id        INTEGER NOT NULL,
     title          TEXT NOT NULL,
     body           TEXT NOT NULL,
     created_date   TEXT NOT NULL,      
     FOREIGN KEY (post_id) REFERENCES posts(id) ON DELETE CASCADE 
);


CREATE TABLE tags (
    id              INTEGER PRIMARY KEY AUTOINCREMENT,
    name            TEXT NOT NULL UNIQUE 

);

CREATE TABLE post_tags (
    post_id   INTEGER NOT NULL,
    tag_id    INTEGER NOT NULL,
    PRIMARY KEY (post_id, tag_id),
    FOREIGN KEY (post_id) REFERENCES posts(id) ON DELETE CASCADE,
    FOREIGN KEY (tag_id)  REFERENCES tags(id) ON DELETE CASCADE
);