create database python_db;
use python_db;
create table users
(
ID integer not null primary key auto_increment,
name varchar(50),
age tinyint,
dept varchar(50),
city varchar(50)
);
#describe users;