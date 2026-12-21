-- seed.sql
-- Sample data for the blog with help of CLAUDE.

INSERT INTO posts (id, title, body, published_date) VALUES
    (1, 'Why I chose Python as my first language',
     'Python was recommended to me by almost everyone when I started studying programming. After a few months, I understand why. The syntax is clean, and I can focus on solving the problem instead of fighting the language.

The biggest surprise was how much you can do with the standard library alone. Reading files, working with dates and even running a small web server are all built in.',
     '2026-01-14'),

    (2, 'My first week with Git',
     'Git confused me at first. Staging, committing and pushing all sounded like the same thing. Then it clicked: a commit is a snapshot saved on my own machine, and a push sends those snapshots to GitHub.

My best tip is to run git status all the time. It always tells you exactly what Git sees and what it expects you to do next.',
     '2026-02-03'),

    (3, 'Understanding SQL joins',
     'Joins were the first SQL topic that really made me stop and think. The idea is simple once you see it: a join combines rows from two tables based on a column they have in common.

An inner join only keeps rows that match in both tables. A left join keeps every row from the first table, even if nothing matches. That difference matters a lot when you want to count things, like the number of comments on each post.',
     '2026-03-10'),

    (4, 'Building my first Flask app',
     'Flask felt surprisingly small after reading about bigger frameworks. A working app is just a few lines: create the app, define a route, return some text.

The part I liked most was templates. Instead of writing HTML inside Python strings, I can keep my pages in separate files and let Jinja fill in the data.',
     '2026-04-05'),

    (5, 'How I plan my study week',
     'I used to study whenever I felt like it, which meant I mostly studied the night before deadlines. This semester I tried planning my week every Sunday evening, and it has made a real difference.

I block out two hours each morning for the hardest subject, and leave the afternoons for smaller tasks. It''s not perfect, but I feel much less stressed.',
     '2026-04-28'),

    (6, 'Virtual environments, explained simply',
     'A virtual environment is a private Python installation for one project. Packages you install inside it do not affect your other projects, and the other way around.

I learned this the hard way when two projects needed different versions of the same package. Now every new project starts with python3 -m venv .venv.',
     '2026-05-19'),

    (7, 'Designing a database for a blog',
     'Designing the database for my blog taught me about many-to-many relationships. A post can have many tags, and a tag can belong to many posts, so neither table can hold the connection on its own.

The solution is a link table that only stores pairs of ids. It looked strange at first, but it makes queries like finding all posts with a given tag very simple.',
     '2026-06-22'),

    (8, 'What I learned from my summer internship',
     'This summer I worked as an intern on a small backend team. The code itself was not the hardest part. Reading other people''s code, asking good questions and writing clear commit messages turned out to matter just as much.

My mentor reviewed every pull request I made, and the feedback was always specific. I now try to review my own code the same way before I ask anyone else to look at it.',
     '2026-08-15'),

    (9, 'Keeping my code secure',
     'Security felt like an advanced topic until I learned how common SQL injection is. If you build a query by gluing user input into a string, a user can change what the query does.

The fix is easy: always use placeholders and pass the values separately. The database then treats the input as data, never as part of the command.',
     '2026-10-07'),

    (10, 'Getting ready for my first developer job interview',
     'I have my first interview for a junior developer position next month. I''m preparing by rebuilding small projects from scratch and explaining each step out loud, as if someone were asking me why I did it that way.

I also made a list of questions to ask them. An interview goes both ways, and I want to know what a normal week on the team looks like.',
     '2026-11-30');

INSERT INTO tags (id, name) VALUES
    (1, 'python'),
    (2, 'flask'),
    (3, 'databases'),
    (4, 'git'),
    (5, 'studying'),
    (6, 'career'),
    (7, 'productivity');

-- Each row links one post to one tag.
INSERT INTO post_tags (post_id, tag_id) VALUES
    (1, 1), (1, 5),
    (2, 4), (2, 5),
    (3, 3), (3, 5),
    (4, 1), (4, 2),
    (5, 5), (5, 7),
    (6, 1), (6, 7),
    (7, 3), (7, 2),
    (8, 6),
    (9, 1), (9, 3),
    (10, 6), (10, 5);

INSERT INTO comments (post_id, title, body, created_date) VALUES
    (1,  'Same experience',     'Python was my first language too, and I agree about the standard library.', '2026-01-15'),
    (2,  'Great tip',           'I run git status after every command now. Thanks!',                         '2026-02-04'),
    (2,  'Question',            'Do you push after every commit, or a few at a time?',                       '2026-02-06'),
    (3,  'Finally makes sense', 'The point about counting with left joins was exactly what I needed.',       '2026-03-11'),
    (4,  'Templates are great', 'Jinja made my code so much cleaner as well.',                               '2026-04-06'),
    (5,  'Trying this',         'I will try the Sunday planning this week.',                                 '2026-04-29'),
    (7,  'Nice explanation',    'The link table finally makes sense to me now.',                             '2026-06-23'),
    (8,  'Inspiring',           'Good reminder that soft skills matter too.',                                '2026-08-16'),
    (9,  'Important topic',     'More students should learn about this early.',                              '2026-10-08'),
    (10, 'Good luck!',          'Hope the interview goes well, let us know how it went.',                    '2026-12-01');