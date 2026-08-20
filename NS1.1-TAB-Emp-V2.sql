DROP TABLE IF EXISTS EMP;

CREATE TABLE EMP
	(EMPID NUMERIC(3),
    ENAME VARCHAR(50),
    DEPT VARCHAR(20),
    DESIG VARCHAR(30),
    GENDER CHAR(6),
    DOJOIN DATE,
    DOBIRTH DATE,
    SALARY NUMERIC(10,2),
    LOCATION VARCHAR(30),
    JTYPE CHAR(1),
    MOBILE NUMERIC(10));
    
INSERT INTO EMP 
VALUES 
(101,'Rajaram Sundaram','sales','Sales Executive','M','2019-01-10','1980-01-16',12000,'chennai','C',9988776655);

INSERT INTO EMP
VALUES
(102,'Abinaya Krishnamoorthy','sales','Sales Executive','F','2021-02-15','1999-03-22',10000,'chennai','T',8978675645),
(103,'Naveen Chidambaram','accounts','Manager Manager','M','2023-01-19','1985-04-18',15000,null,'R',8698756432),
(104,'Shabeer Salman Khan','accounts','Junior Executive','M','2023-02-26','1990-06-14',10000,'delhi','C',9089876776),
(105,'Sureshkumar Venkatesan','sales','Sales Manager','M','2016-04-29','1999-07-31',38000,'chennai','R',9887342312),
(106,'Gayathri Srinivasan','IT','Developer Developer','F','2018-06-30','1980-12-11',60000,'delhi','R',8923546123),
(107,'Anu Rajagopal','IT','Testing Testing','F','2015-08-23','2003-09-10',12000,'bangalore','I',7865321986),
(108,'Ashokumar Maheswaran','IT','Testing Testing','M','2023-12-17','2001-06-15',12000,null,'I',8900334455),
(109,'Charles Joseph','sales','Sales Manager','M','2024-07-16','2000-05-05',38000,'delhi','R',8971134231),
(110,'Ashok Narayanan','IT','Developer Developer','M','2024-03-13','1999-08-23',45000,'bangalore','R',9003276765),
(111,'Annie David','accounts','Manager Manager','F','2024-02-21','1985-07-07',15000,'delhi','R',9677254321),
(112,'Kavya Rajkumar','sales','Sales Executive','F','2023-05-14','1989-11-27',12000,'bangalore','I',8220797988);

    