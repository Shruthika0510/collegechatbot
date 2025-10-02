-- phpMyAdmin SQL Dump
-- version 2.11.6
-- http://www.phpmyadmin.net
--
-- Host: localhost
-- Generation Time: Dec 01, 2024 at 05:05 AM
-- Server version: 5.0.51
-- PHP Version: 5.2.6

SET SQL_MODE="NO_AUTO_VALUE_ON_ZERO";


/*!40101 SET @OLD_CHARACTER_SET_CLIENT=@@CHARACTER_SET_CLIENT */;
/*!40101 SET @OLD_CHARACTER_SET_RESULTS=@@CHARACTER_SET_RESULTS */;
/*!40101 SET @OLD_COLLATION_CONNECTION=@@COLLATION_CONNECTION */;
/*!40101 SET NAMES utf8 */;

--
-- Database: `chatbot_college`
--

-- --------------------------------------------------------

--
-- Table structure for table `cc_admin`
--

CREATE TABLE `cc_admin` (
  `username` varchar(20) NOT NULL,
  `password` varchar(20) NOT NULL
) ENGINE=InnoDB DEFAULT CHARSET=latin1;

--
-- Dumping data for table `cc_admin`
--

INSERT INTO `cc_admin` (`username`, `password`) VALUES
('admin', 'admin');

-- --------------------------------------------------------

--
-- Table structure for table `cc_category`
--

CREATE TABLE `cc_category` (
  `id` int(11) NOT NULL,
  `category` varchar(30) NOT NULL,
  `details` text NOT NULL,
  `user_query` varchar(200) NOT NULL
) ENGINE=InnoDB DEFAULT CHARSET=latin1;

--
-- Dumping data for table `cc_category`
--

INSERT INTO `cc_category` (`id`, `category`, `details`, `user_query`) VALUES
(1, 'Courses', '', ''),
(2, 'Infrasturcture', '', '');

-- --------------------------------------------------------

--
-- Table structure for table `cc_course`
--

CREATE TABLE `cc_course` (
  `id` int(11) NOT NULL,
  `course` text NOT NULL,
  `level` varchar(20) NOT NULL,
  `fees` varchar(30) NOT NULL,
  `user_query` text NOT NULL,
  `tokens` text NOT NULL,
  `category` varchar(30) NOT NULL
) ENGINE=InnoDB DEFAULT CHARSET=latin1;

--
-- Dumping data for table `cc_course`
--

INSERT INTO `cc_course` (`id`, `course`, `level`, `fees`, `user_query`, `tokens`, `category`) VALUES
(1, 'B.Sc. Farm Science', 'UG', '30000', 'what are the courses in ug?, ug courses, ug course list?,B.Sc Courses?, what is the fees of Bsc farm science?,list out the undergraduate courses', 'course,ug,ug,course,ug,course,list,bsc,course,fee,bsc,farm,science,list,undergraduate,course,course', 'course'),
(2, 'B.Sc. Marine Science', 'UG', '30000', 'what are the courses in ug?, ug courses, ug course list?,B.Sc Courses? what is the fees of Bsc Marine science?,list out the undergraduate courses', 'course,ug,ug,course,list,bsc,degree,fee,marine,science,undergraduate', 'course'),
(3, 'B.Sc. Physical Education', 'UG', '20000', 'what are the courses in ug?, ug courses, ug course list?,B.Sc Courses? what is the fees of Bsc Physical education?,list out the undergraduate courses', 'course,ug,ug,course,list,bsc,degree,fee,physical,education,undergraduate', 'course'),
(4, 'B.Sc. Chemistry', 'UG', '20000', 'what are the courses in ug?, ug courses, ug course list?,B.Sc Courses? what is the fees of Bsc chemistry?,list out the undergraduate courses,undergraduate', 'course,ug,ug,course,list,bsc,degree,fee,chemistry', 'course'),
(5, 'B.Sc. Microbiology', 'UG', '40000', 'what are the courses in ug?, ug courses, ug course list?,B.Sc Courses? what is the fees of Bsc microbiology?,list out the undergraduate courses', 'course,ug,ug,course,list,bsc,degree,fee,microbiology,undergraduate', 'course'),
(6, 'B.Sc. Computer Science', 'UG', '30000', 'what are the courses in ug?, ug courses, ug course list?,B.Sc Courses? what is the fees of Bsc computer science?,list out the undergraduate courses', 'course,ug,ug,course,list,bsc,degree,fee,computer,science,undergraduate', 'course'),
(7, 'B.C.A', 'UG', '30000', 'what are the courses in ug?, ug courses, ug course list?,B.Sc Courses? what is the fees of bca?,list out the undergraduate courses', 'course,ug,ug,course,list,bca,degree,fee,computer,science,undergraduate', 'course'),
(8, 'B.Sc. Mathematics (Aided)', 'UG', '20000', 'what are the courses in ug?, ug courses, ug course list?,B.Sc Courses? what is the fees of Bsc Mathematics (Aided),list out the undergraduate courses,undergraduate', 'course,ug,ug,course,list,bsc,degree,fee,mathematic,aided,undergraduate', 'course'),
(9, 'B.Sc. Physics (Aided)', 'UG', '20000', 'what are the courses in ug?, ug courses, ug course list?,B.Sc Courses? what is the fees of Bsc physics (Aided),list out the undergraduate courses', 'course,ug,ug,course,list,bsc,degree,fee,physics,aided,undergraduate', 'course'),
(10, 'B.Sc. Chemistry (Aided)', 'UG', '30000', 'what are the courses in ug?, ug courses, ug course list?,B.Sc Courses? what is the fees of Bsc chemistry (Aided),list out the undergraduate courses', 'course,ug,ug,course,list,bsc,degree,fee,chemistry,aided,undergraduate', 'course'),
(11, 'B.Sc. Zoology (Aided)', 'UG', '30000', 'what are the courses in ug?, ug courses, ug course list?,B.Sc Courses? what is the fees of Bsc zoology (Aided),list out the undergraduate courses', 'course,ug,ug,course,list,bsc,degree,fee,zoology,aided,undergraduate', 'course'),
(12, 'B.Sc. Computer Science (Aided)', 'UG', '40000', 'what are the courses in ug?, ug courses, ug course list?,B.Sc Courses? what is the fees of Bsc computer science (Aided)?,list out the undergraduate courses', 'course,ug,ug,course,list,bsc,degree,fee,computer,science,aided,undergraduate', 'course'),
(13, 'B.Com', 'UG', '30000', 'what are the courses in ug?, ug courses, ug course list?,bcom Courses? what is the fees of B.Com? commerce? bcom commerce,list out the undergraduate courses', 'course,ug,ug,course,list,degree,fee,bcom,commerce,undergraduate', 'course'),
(14, 'B.Com Banking & Finance', 'UG', '10000', 'what are the courses in ug?, ug courses, ug course list?,bcom Courses? what is the fees of BCom Banking & finance?,list out the undergraduate courses', 'course,ug,ug,course,list,degree,fee,bcom,banking,finance,undergraduate', 'course'),
(15, 'B.Com Banking & E-Commerce', 'UG', '15000', 'what are the courses in ug?, ug courses, ug course list?,bcom Courses? what is the fees of BCom Banking & E-Commerce?,list out the undergraduate courses ', 'course,ug,ug,course,list,degree,fee,bcom,banking,e,commenrce,undergraduate', 'course'),
(16, 'B.Com Corporate Secretaryship', 'UG', '20000', 'what are the courses in ug?, ug courses, ug course list?,bcom Courses? what is the fees of BCom Corporate Secretaryship?,list out the undergraduate courses', 'course,ug,ug,course,list,degree,fee,bcom,corporate,secretaryship,undergraduate', 'course'),
(17, 'B.Com (Aided)', 'UG', '30000', 'what are the courses in ug?, ug courses, ug course list?,bcom Courses? what is the fees of B.Com (Aided)? bcom aided course,list out the undergraduate courses', 'course,ug,ug,course,list,degree,fee,bcom,aided,undergraduate', 'course'),
(18, 'B.B.A', 'UG', '40000', 'what are the courses in ug?, ug courses, ug course list?,bba Courses? what is the fees of b.b.a? bba course,list out the undergraduate courses', 'course,ug,ug,course,list,degree,fee,bba,undergraduate', 'course'),
(19, 'B.B.A Shipping and Logistics M', 'UG', '30000', 'what are the courses in ug?, ug courses, ug course list?,bba Courses? what is the fees of b.b.a Shipping and Logistics M? bba logistic management,list out the undergraduate courses', 'course,ug,ug,course,list,degree,fee,bba,logistic,management,undergraduate', 'course'),
(20, 'B.A. Economics', 'UG', '10000', 'what are the courses in ug?, ug courses, ug course list?,ba Courses? what is the fees of b.a economics? ba course,list out the undergraduate courses', 'course,ug,ug,course,list,degree,fee,economic,undergraduate', 'course'),
(21, 'B.A. Economics (Aided)', 'UG', '10000', 'what are the courses in ug?, ug courses, ug course list?,ba Courses? what is the fees of b.a economics aided? ba course,list out the undergraduate courses', 'course,ug,ug,course,list,degree,fee,economic,aided,undergraduate', 'course'),
(22, 'B.A. Tamil', 'UG', '10000', 'what are the courses in ug?, ug courses, ug course list?,ba Courses? what is the fees of b.a tamil? ba course,list out the undergraduate courses', 'course,ug,ug,course,list,degree,fee,tamil,undergraduate', 'course'),
(23, 'B.A. English', 'UG', '10000', 'what are the courses in ug?, ug courses, ug course list?,ba Courses? what is the fees of b.a english? ba course,list out the undergraduate courses', 'course,ug,ug,course,list,degree,fee,english,undergraduate', 'course'),
(24, 'B.A. History (Aided)', 'UG', '10000', 'what are the courses in ug?, ug courses, ug course list?,ba Courses? what is the fees of b.a history aided? ba course,list out the undergraduate courses', 'course,ug,ug,course,list,degree,fee,history,aided,undergraduate', 'course'),
(25, 'B.Sc. Criminology and Forensic', 'UG', '40000', 'what are the courses in ug?, ug courses, ug course list?,bsc Courses? what is the fees of b.sc criminology and forensic? bsc course,list out the undergraduate courses', 'course,ug,ug,course,list,degree,fee,bsc,criminology,forensic,undergraduate', 'course'),
(26, 'B.A. Criminology & Police Admi', 'UG', '40000', 'what are the courses in ug?, ug courses, ug course list?,ba Courses? what is the fees of b.a criminology & police Admi? ba course,list out the undergraduate courses', 'course,ug,ug,course,list,degree,fee,bsc,criminology,poilce,admi,undergraduate', 'course'),
(27, 'B.A. Public Administration (TNPSC)', 'UG', '10000', 'what are the courses in ug?, ug courses, ug course list?,ba Courses? what is the fees of b.a Public Administration (TNPSC)? ba course,list out the undergraduate courses', 'course,ug,ug,course,list,degree,fee,public,administration,tnpsc,undergraduate', 'course'),
(28, 'M.Sc. Computer Science', 'PG', '20000', 'what are the courses in pg?, pg courses, pg course list?,msc Courses? what is the fees of m.sc computer science? msc course,list out the postgraduate courses', 'course,pg,course,list,degree,fee,computer,science,postgraduate', 'course'),
(29, 'M.Sc. Computer Science with Artificial Intelligence', 'PG', '60000', 'what are the courses in pg?, pg courses, pg course list?,msc Courses? what is the fees of m.sc computer science with Artificial Intelligence?, msc course,list out the postgraduate courses', 'course,pg,course,list,degree,fee,computer,science,artificial,intelligence,postgraduate', 'course'),
(30, 'M.C.A. (AICTE Approved)', 'PG', '60000', 'what are the courses in pg?, pg courses, pg course list?,msc Courses? what is the fees of M.C.A. (AICTE Approved)? mca course,list out the postgraduate courses', 'course,pg,course,list,degree,fee,mca,aicte,approved,postgraduate', 'course'),
(31, 'M.Sc. Mathematics (Aided)', 'PG', '40000', 'what are the courses in pg?, pg courses, pg course list?,msc Courses? what is the fees of M.Sc Mathematics (Aided)? msc maths course', 'course,pg,course,list,degree,fee,msc,mathematic,aided,math', 'course'),
(32, 'M.Sc. Physics', 'PG', '30000', 'what are the courses in pg?, pg courses, pg course list?,msc Courses? what is the fees of M.Sc physics? msc course', 'course,pg,course,list,degree,fee,msc,physic', 'course'),
(33, 'M.Sc. Chemistry', 'PG', '30000', 'what are the courses in pg?, pg courses, pg course list?,msc Courses? what is the fees of M.Sc chemistry? msc course', 'course,pg,course,list,degree,fee,msc,chemistry', 'course'),
(34, 'M.A Tamil', 'PG', '20000', 'what are the courses in pg?, pg courses, pg course list?,ma Courses? what is the fees of M.A Tamil? MA course', 'course,pg,course,list,degree,fee,ma,tamil', 'course'),
(35, 'M.A. English', 'PG', '20000', 'what are the courses in pg?, pg courses, pg course list?,ma Courses? what is the fees of M.A English? MA course', 'course,pg,course,list,degree,fee,ma,english', 'course'),
(36, 'M.A. History', 'PG', '30000', 'what are the courses in pg?, pg courses, pg course list?,ma Courses? what is the fees of M.A History? MA course', 'course,pg,course,list,degree,fee,ma,history', 'course'),
(37, 'M.A. Economics (Aided)', 'PG', '20000', 'what are the courses in pg?, pg courses, pg course list?,ma Courses? what is the fees of M.A Economics (aided)? MA course', 'course,pg,course,list,degree,fee,ma,economic,aided', 'course'),
(38, 'Ph.D in Mathematics', 'Ph.D', '70000', 'what are the courses in pg?, pg courses, pg course list?,phd Courses? what is the fees of Ph.D in Mathematics? phd course', 'course,list,degree,fee,phd,mathematic,math', 'course'),
(39, 'Ph.D in Chemistry', 'Ph.D', '70000', 'what are the courses in pg?, pg courses, pg course list?,phd Courses? what is the fees of Ph.D in Chemistry? phd course', 'course,list,degree,fee,phd,chemistry', 'course'),
(40, 'Ph.D in Zoology', 'Ph.D', '70000', 'what are the courses in pg?, pg courses, pg course list?,phd Courses? what is the fees of Ph.D in Zoology? phd course', 'course,list,degree,fee,phd,zoology', 'course'),
(41, 'Ph.D in Microbiology', 'Ph.D', '80000', 'what are the courses in pg?, pg courses, pg course list?,phd Courses? what is the fees of Ph.D in Microbiology? phd course', 'course,list,degree,fee,phd,microbiology', 'course'),
(42, 'Ph.D in Computer Science', 'Ph.D', '90000', 'what are the courses in pg?, pg courses, pg course list?,phd Courses? what is the fees of Ph.D in Computer Science? phd course', 'course,list,degree,fee,phd,computer,science', 'course'),
(43, 'Ph.D in Physics', 'Ph.D', '70000', 'what are the courses in pg?, pg courses, pg course list?,phd Courses? what is the fees of Ph.D in Physics? phd course', 'course,list,degree,fee,phd,physics', 'course'),
(44, 'Ph.D in Botany', 'Ph.D', '70000', 'what are the courses in pg?, pg courses, pg course list?,phd Courses? what is the fees of Ph.D in Botany? phd course', 'course,list,degree,fee,phd,botany', 'course'),
(45, 'Ph.D in English', 'Ph.D', '70000', 'what are the courses in pg?, pg courses, pg course list?,phd Courses? what is the fees of Ph.D in English? phd course', 'course,list,degree,fee,phd,english', 'course'),
(46, 'Ph.D in History', 'Ph.D', '70000', 'what are the courses in pg?, pg courses, pg course list?,phd Courses? what is the fees of Ph.D in History? phd course', 'course,list,degree,fee,phd,history', 'course'),
(47, 'Ph.D in Economics', 'Ph.D', '70000', 'what are the courses in pg?, pg courses, pg course list?,phd Courses? what is the fees of Ph.D in Economics? phd course', 'course,list,degree,fee,phd,economic', 'course'),
(48, 'Ph.D in Commerce', 'Ph.D', '70000', 'what are the courses in pg?, pg courses, pg course list?,phd Courses? what is the fees of Ph.D in Commerce? phd course', 'course,list,degree,fee,phd,commerce', 'course'),
(49, 'The college is open from 8am to 5pm, Monday to Saturday.', '', '', 'What are the college timings?,When is the college open?,What are your hours of operation?', 'college,timing,college,open,hour,operation', 'Information'),
(50, 'You can contact the college at <br>+91 461 2375988, +91 6369227875,<br>principal@Kamarajcollege.ac.in,<br> 482, Tiruchendur Road, Thoothukudi, 628 003', '', '', 'How can I contact the college?,What is the college telephone number?,Can I get your contact number? contact mobile number?,Where is the college located?,What is the college address?,How can I reach the college? where is the college location?', 'contact,college,college,telephone,number,contact,number,contact,mobile,number,college,located,college,addres,reach,college,college,location', 'Information'),
(51, 'UG & PG Courses [Science Courses, Business, Economics & Commerce, Language & History, Services], Doctoral Programs', '', '', 'What courses are offered in the college?,Can you tell me about the  courses?,What are the department in the college?', 'course,offered,college,tell,department', 'Information');

-- --------------------------------------------------------

--
-- Table structure for table `cc_register`
--

CREATE TABLE `cc_register` (
  `id` int(11) NOT NULL,
  `name` varchar(20) NOT NULL,
  `mobile` bigint(20) NOT NULL,
  `email` varchar(40) NOT NULL,
  `location` varchar(30) NOT NULL,
  `uname` varchar(20) NOT NULL,
  `pass` varchar(20) NOT NULL,
  `create_date` varchar(20) NOT NULL,
  `otp` varchar(10) NOT NULL,
  `status` int(11) NOT NULL
) ENGINE=InnoDB DEFAULT CHARSET=latin1;

--
-- Dumping data for table `cc_register`
--

INSERT INTO `cc_register` (`id`, `name`, `mobile`, `email`, `location`, `uname`, `pass`, `create_date`, `otp`, `status`) VALUES
(1, 'Raj', 9638578454, 'raj@gmail.com', 'Chennai', 'raj', '123456', '27-04-2024', '', 0),
(2, 'Suresh', 9856745221, 'suresh@gmail.com', 'Madurai', 'suresh', '123456', '28-04-2024', '', 0);
