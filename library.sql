drop table if exists books;
create table if not exists books(
id integer primary key autoincrement,
title varchar(20),
year_of_publication integer,
price integer,
print_turn integer,
circulation integer,
ISBN integer,
publisher_id integer,
designer_id integer
);
drop table if exists staffs;
create table if not exists staffs(
id integer primary key autoincrement,
name varchar(20),
family varchar(30),
national_code integer,
roll_id varchar(30)
);
drop table if exists members;
create table if not exists members(
id integer primary key autoincrement,
name varchar(20),
family varchar(30),
national_code integer,
registration_date integer,
expiration_date integer
);
drop table if exists writers;
create table if not exists writers(
id integer primary key autoincrement,
name varchar(20),
family varchar(30)
);
drop table if exists donors;
create table if not exists donors(
id integer primary key autoincrement,
name varchar(20),
family varchar(30),
national_code integer
);
drop table if exists publishers;
create table if not exists publishers(
id integer primary key autoincrement,
name varchar(20),
address varchar(30),
phone_number integer,
email varchar(30)
);
drop table if exists genres;
create table if not exists genres(
id integer primary key autoincrement,
name varchar(20)
);
drop table if exists sources;
create table if not exists sources(
id integer primary key autoincrement,
name varchar(20),
author_name varchar(30)
);
drop table if exists translators;
create table if not exists translators(
id integer primary key autoincrement,
name varchar(20),
family varchar(30)
);
drop table if exists designers;
create table if not exists designers(
id integer primary key autoincrement,
name varchar(20),
family varchar(30)
);
drop table if exists book_source;
create table if not exists book_source(
id integer primary key autoincrement,
book_id integer,
source_id integer
);
drop table if exists book_translator;
create table if not exists book_translator(
id integer primary key autoincrement,
book_id integer,
translator_id integer
);
drop table if exists book_writer;
create table if not exists book_writer(
id integer primary key autoincrement,
book_id integer,
writer_id integer
);
drop table if exists book_genre;
create table if not exists book_genre(
id integer primary key autoincrement,
book_id integer,
genre_id integer
);
drop table if exists rents;
create table if not exists rents(
id integer primary key autoincrement,
received_date integer,
return_date integer,
book_id integer,
member_id integer,
staff_id integer
);
drop table if exists rolls;
create table if not exists rolls(
id integer primary key autoincrement,
name varchar(20)
);
drop table if exists authors;
create table if not exists authors(
id integer primary key autoincrement,
name varchar(20),
family varchar(20)
);