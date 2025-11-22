-- MySQL dump 10.13  Distrib 8.0.41, for Win64 (x86_64)
--
-- Host: localhost    Database: todo_db
-- ------------------------------------------------------
-- Server version	9.2.0

/*!40101 SET @OLD_CHARACTER_SET_CLIENT=@@CHARACTER_SET_CLIENT */;
/*!40101 SET @OLD_CHARACTER_SET_RESULTS=@@CHARACTER_SET_RESULTS */;
/*!40101 SET @OLD_COLLATION_CONNECTION=@@COLLATION_CONNECTION */;
/*!50503 SET NAMES utf8 */;
/*!40103 SET @OLD_TIME_ZONE=@@TIME_ZONE */;
/*!40103 SET TIME_ZONE='+00:00' */;
/*!40014 SET @OLD_UNIQUE_CHECKS=@@UNIQUE_CHECKS, UNIQUE_CHECKS=0 */;
/*!40014 SET @OLD_FOREIGN_KEY_CHECKS=@@FOREIGN_KEY_CHECKS, FOREIGN_KEY_CHECKS=0 */;
/*!40101 SET @OLD_SQL_MODE=@@SQL_MODE, SQL_MODE='NO_AUTO_VALUE_ON_ZERO' */;
/*!40111 SET @OLD_SQL_NOTES=@@SQL_NOTES, SQL_NOTES=0 */;

--
-- Table structure for table `alembic_version`
--

DROP TABLE IF EXISTS `alembic_version`;
/*!40101 SET @saved_cs_client     = @@character_set_client */;
/*!50503 SET character_set_client = utf8mb4 */;
CREATE TABLE `alembic_version` (
  `version_num` varchar(32) NOT NULL,
  PRIMARY KEY (`version_num`)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_0900_ai_ci;
/*!40101 SET character_set_client = @saved_cs_client */;

--
-- Dumping data for table `alembic_version`
--

LOCK TABLES `alembic_version` WRITE;
/*!40000 ALTER TABLE `alembic_version` DISABLE KEYS */;
INSERT INTO `alembic_version` VALUES ('fb25ba6b65dc');
/*!40000 ALTER TABLE `alembic_version` ENABLE KEYS */;
UNLOCK TABLES;

--
-- Table structure for table `todos`
--

DROP TABLE IF EXISTS `todos`;
/*!40101 SET @saved_cs_client     = @@character_set_client */;
/*!50503 SET character_set_client = utf8mb4 */;
CREATE TABLE `todos` (
  `id` int NOT NULL AUTO_INCREMENT,
  `uuid` char(36) NOT NULL,
  `user_id` int NOT NULL,
  `title` varchar(255) NOT NULL,
  `scheduled_date` date NOT NULL,
  `priority` varchar(20) NOT NULL,
  `status` varchar(20) NOT NULL,
  `description` text,
  `created_at` datetime NOT NULL DEFAULT (now()),
  `updated_at` datetime NOT NULL DEFAULT (now()),
  `deleted_at` datetime DEFAULT NULL,
  PRIMARY KEY (`id`),
  UNIQUE KEY `uuid` (`uuid`),
  KEY `user_id` (`user_id`),
  KEY `ix_todos_id` (`id`),
  CONSTRAINT `todos_ibfk_1` FOREIGN KEY (`user_id`) REFERENCES `users` (`id`)
) ENGINE=InnoDB AUTO_INCREMENT=42 DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_0900_ai_ci;
/*!40101 SET character_set_client = @saved_cs_client */;

--
-- Dumping data for table `todos`
--

LOCK TABLES `todos` WRITE;
/*!40000 ALTER TABLE `todos` DISABLE KEYS */;
INSERT INTO `todos` VALUES (1,'d90873b0-4743-4c17-9ed9-4e1f89124c1d',1,'Complete FastAPI project','2025-11-22','high','pending','Auto-generated todo for Saurabh Shukla','2025-11-22 14:08:12','2025-11-22 14:08:12',NULL),(2,'66048f26-02e6-48eb-96db-a42b38759723',1,'Fix API bugs','2025-11-22','medium','pending','Auto-generated todo for Saurabh Shukla','2025-11-22 14:08:12','2025-11-22 14:08:12',NULL),(3,'f2808b6b-5bab-4987-8e9e-7351f8159fa2',1,'Optimize database','2025-11-22','low','pending','Auto-generated todo for Saurabh Shukla','2025-11-22 14:08:12','2025-11-22 14:08:12',NULL),(4,'a2a0bc80-13db-4b56-a648-dbb7e2c92046',1,'Prepare admin panel UI','2025-11-22','high','pending','Auto-generated todo for Saurabh Shukla','2025-11-22 14:08:12','2025-11-22 14:08:12',NULL),(5,'c959d42d-b2d4-4438-aab1-297a0982eb56',1,'Write documentation','2025-11-22','medium','pending','Auto-generated todo for Saurabh Shukla','2025-11-22 14:08:12','2025-11-22 14:08:12',NULL),(6,'d73a3936-a703-4be2-92d2-96404c392931',1,'Test API endpoints','2025-11-22','low','pending','Auto-generated todo for Saurabh Shukla','2025-11-22 14:08:12','2025-11-22 14:08:12',NULL),(7,'07ba18b8-8f6f-4424-aced-c81529208d9e',1,'Create frontend screens','2025-11-22','high','pending','Auto-generated todo for Saurabh Shukla','2025-11-22 14:08:12','2025-11-22 14:08:12',NULL),(8,'c9a16cce-73b6-4cab-9608-cf474adc58dd',1,'Refactor folder structure (Laravel Style)','2025-11-22','medium','pending','Auto-generated todo for Saurabh Shukla','2025-11-22 14:08:12','2025-11-22 14:08:12',NULL),(9,'fda96c6b-c77b-424f-a533-8dfbf6ab70b5',2,'Complete FastAPI project','2025-11-22','high','pending','Auto-generated todo for Devendra Kumar','2025-11-22 14:08:12','2025-11-22 14:08:12',NULL),(10,'685588b6-d791-4393-9382-721692c4a800',2,'Fix API bugs','2025-11-22','medium','pending','Auto-generated todo for Devendra Kumar','2025-11-22 14:08:12','2025-11-22 14:08:12',NULL),(11,'db7a9864-4f53-4b15-8075-9738cf5571cd',2,'Optimize database','2025-11-22','low','pending','Auto-generated todo for Devendra Kumar','2025-11-22 14:08:12','2025-11-22 14:08:12',NULL),(12,'e27ee215-010c-4a15-88c8-d9e91ab4b016',2,'Prepare admin panel UI','2025-11-22','high','pending','Auto-generated todo for Devendra Kumar','2025-11-22 14:08:12','2025-11-22 14:08:12',NULL),(13,'d7fe34c5-e597-4074-b6d5-fa6803820dfd',2,'Write documentation','2025-11-22','medium','pending','Auto-generated todo for Devendra Kumar','2025-11-22 14:08:12','2025-11-22 14:08:12',NULL),(14,'0371a892-560a-4fa8-9c74-3738d946f6ab',2,'Test API endpoints','2025-11-22','low','pending','Auto-generated todo for Devendra Kumar','2025-11-22 14:08:12','2025-11-22 14:08:12',NULL),(15,'fe89a1d1-afce-40bb-a8cf-1329fd166b4e',2,'Create frontend screens','2025-11-22','high','pending','Auto-generated todo for Devendra Kumar','2025-11-22 14:08:12','2025-11-22 14:08:12',NULL),(16,'4764e58f-184f-46f4-8c23-3759ea94033d',2,'Refactor folder structure (Laravel Style)','2025-11-22','medium','pending','Auto-generated todo for Devendra Kumar','2025-11-22 14:08:12','2025-11-22 14:08:12',NULL),(17,'7143ac3d-9687-4635-9cee-e923a17dc47e',3,'Complete FastAPI project','2025-11-22','high','pending','Auto-generated todo for Admin User','2025-11-22 14:08:12','2025-11-22 14:08:12',NULL),(18,'e8928a32-4ce2-4c8c-bcb8-a3917d6cbbb9',3,'Fix API bugs','2025-11-22','medium','pending','Auto-generated todo for Admin User','2025-11-22 14:08:12','2025-11-22 14:08:12',NULL),(19,'31724408-ea6c-41fa-ba56-66ce86a193a3',3,'Optimize database','2025-11-22','low','pending','Auto-generated todo for Admin User','2025-11-22 14:08:12','2025-11-22 14:08:12',NULL),(20,'03b28066-630e-4954-bc6f-f528f1249a94',3,'Prepare admin panel UI','2025-11-22','high','pending','Auto-generated todo for Admin User','2025-11-22 14:08:12','2025-11-22 14:08:12',NULL),(21,'c654fcbe-48cf-40ef-8e13-9dd083498ec6',3,'Write documentation','2025-11-22','medium','pending','Auto-generated todo for Admin User','2025-11-22 14:08:12','2025-11-22 14:08:12',NULL),(22,'b1f98c2c-99d6-4dfe-b08e-dab7e11c797b',3,'Test API endpoints','2025-11-22','low','pending','Auto-generated todo for Admin User','2025-11-22 14:08:12','2025-11-22 14:08:12',NULL),(23,'0327ce3a-17e4-48f6-ba68-696eee1e0d98',3,'Create frontend screens','2025-11-22','high','pending','Auto-generated todo for Admin User','2025-11-22 14:08:12','2025-11-22 14:08:12',NULL),(24,'15407566-4d08-4798-b6b5-21f33da1faae',3,'Refactor folder structure (Laravel Style)','2025-11-22','medium','pending','Auto-generated todo for Admin User','2025-11-22 14:08:12','2025-11-22 14:08:12',NULL),(25,'a21e609f-7846-48da-956f-3ee3f927ef27',4,'Complete FastAPI project','2025-11-22','high','pending','Auto-generated todo for Test User','2025-11-22 14:08:12','2025-11-22 14:08:12',NULL),(26,'b2779ad8-046f-4041-a0b1-ffd820900102',4,'Fix API bugs','2025-11-22','medium','pending','Auto-generated todo for Test User','2025-11-22 14:08:12','2025-11-22 14:08:12',NULL),(27,'67ad2cfd-55a0-4846-8a5f-7d8798404141',4,'Optimize database','2025-11-22','low','pending','Auto-generated todo for Test User','2025-11-22 14:08:12','2025-11-22 14:08:12',NULL),(28,'6c85f557-0797-445f-a3ea-8a102b943d83',4,'Prepare admin panel UI','2025-11-22','high','pending','Auto-generated todo for Test User','2025-11-22 14:08:12','2025-11-22 14:08:12',NULL),(29,'36adcd7c-f4e8-49b5-bac0-8715222129fe',4,'Write documentation','2025-11-22','medium','pending','Auto-generated todo for Test User','2025-11-22 14:08:12','2025-11-22 14:08:12',NULL),(30,'e08025bd-b3b9-477b-9d23-3ea66cfa360d',4,'Test API endpoints','2025-11-22','low','pending','Auto-generated todo for Test User','2025-11-22 14:08:12','2025-11-22 14:08:12',NULL),(31,'04f3ede7-d045-4662-95f3-d503965219aa',4,'Create frontend screens','2025-11-22','high','pending','Auto-generated todo for Test User','2025-11-22 14:08:12','2025-11-22 14:08:12',NULL),(32,'f472a859-b620-4ca2-a489-fe018d4e9a31',4,'Refactor folder structure (Laravel Style)','2025-11-22','medium','pending','Auto-generated todo for Test User','2025-11-22 14:08:12','2025-11-22 14:08:12',NULL),(33,'6a2486ca-71cc-439d-bb8f-433ef037cf17',5,'Complete FastAPI project','2025-11-22','high','pending','Auto-generated todo for Guest User','2025-11-22 14:08:12','2025-11-22 14:08:12',NULL),(34,'f417f22b-e28d-463c-b126-795c7f4cd43d',5,'Fix API bugs','2025-11-22','medium','pending','Auto-generated todo for Guest User','2025-11-22 14:08:12','2025-11-22 14:08:12',NULL),(35,'07933c77-b4aa-4989-8308-4bac3c0699b0',5,'Optimize database','2025-11-22','low','pending','Auto-generated todo for Guest User','2025-11-22 14:08:12','2025-11-22 14:08:12',NULL),(36,'3c9a1ea0-e7cf-40bd-9ce7-a197efb450ab',5,'Prepare admin panel UI','2025-11-22','high','pending','Auto-generated todo for Guest User','2025-11-22 14:08:12','2025-11-22 14:08:12',NULL),(37,'b23c45df-e9c9-44ae-a928-281cf17ff2f2',5,'Write documentation','2025-11-22','medium','pending','Auto-generated todo for Guest User','2025-11-22 14:08:12','2025-11-22 14:08:12',NULL),(38,'b989a120-6fd1-4ac7-889a-8f0a6bc125f9',5,'Test API endpoints','2025-11-22','low','pending','Auto-generated todo for Guest User','2025-11-22 14:08:12','2025-11-22 14:08:12',NULL),(39,'1700ef6c-b1c5-4e88-a99d-15bac429f3ca',5,'Create frontend screens','2025-11-22','high','pending','Auto-generated todo for Guest User','2025-11-22 14:08:12','2025-11-22 14:08:12',NULL),(40,'d0db22ce-20b4-4893-a90d-2d2b516e30a9',5,'Refactor folder structure (Laravel Style)','2025-11-22','medium','pending','Auto-generated todo for Guest User','2025-11-22 14:08:12','2025-11-22 14:08:12',NULL);
/*!40000 ALTER TABLE `todos` ENABLE KEYS */;
UNLOCK TABLES;

--
-- Table structure for table `users`
--

DROP TABLE IF EXISTS `users`;
/*!40101 SET @saved_cs_client     = @@character_set_client */;
/*!50503 SET character_set_client = utf8mb4 */;
CREATE TABLE `users` (
  `id` int NOT NULL AUTO_INCREMENT,
  `uuid` char(36) NOT NULL,
  `username` varchar(50) NOT NULL,
  `email` varchar(100) NOT NULL,
  `password` varchar(200) DEFAULT NULL,
  `created_at` datetime NOT NULL DEFAULT (now()),
  `updated_at` datetime NOT NULL DEFAULT (now()),
  `deleted_at` datetime DEFAULT NULL,
  PRIMARY KEY (`id`),
  UNIQUE KEY `email` (`email`),
  UNIQUE KEY `uuid` (`uuid`),
  KEY `ix_users_id` (`id`)
) ENGINE=InnoDB AUTO_INCREMENT=7 DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_0900_ai_ci;
/*!40101 SET character_set_client = @saved_cs_client */;

--
-- Dumping data for table `users`
--

LOCK TABLES `users` WRITE;
/*!40000 ALTER TABLE `users` DISABLE KEYS */;
INSERT INTO `users` VALUES (1,'342aa27f-3389-4bea-94fe-e3686219da21','Saurabh Shukla','saurabh.shukla@gmail.com','scrypt:32768:8:1$dvgdnosUOVICwjFK$678a7516fb174ec6228ac5adcfaffb559b4b3dfb3a1dbc6f516f616a26232ce91481541434b5911f5e0fd3150e358c86714d71657eefe05c2e7561a2c6591a82','2025-11-22 14:08:11','2025-11-22 14:08:11',NULL),(2,'e5a9a7bd-567e-4aad-9b4c-c84ec458ee8a','Devendra Kumar','devendra.kumar@gmail.com','scrypt:32768:8:1$hGBddDVDDOlDpyW8$a738052f956f8cdcf116a3a5f7e94f8b17ebc23198f36ce25780705611a25e3e11f10a616152b9acc867c71e1ff636340dd3a55b77c4c82d7927a98def33f6fa','2025-11-22 14:08:12','2025-11-22 14:08:12',NULL),(3,'097e4585-a822-40b2-847f-42ccca6220ea','Admin User','admin@example.com','scrypt:32768:8:1$v0lgHALC18SxtIPq$104bdc5cab3e7b01b24949737ca9ccac7fc88bdb7d8ef3d0d7f9c267ce0667fb79b108a1e3a060baf38c0534f7421c29f92195d76bc6f5fe84b2e40cdf794522','2025-11-22 14:08:12','2025-11-22 14:08:12',NULL),(4,'ecf6eb79-d9f7-4774-aa9e-dbe6645ba469','Test User','test@example.com','scrypt:32768:8:1$1mr3mJAClA7WUoA0$cd7c0311c0edf144d8139786a63d14e063e07cff44c35e6146ef76444a54b755b201e5ccfe69a4f8a849b99d2ba50bb3fc2e7f25b0306477c87ae4364dafbd44','2025-11-22 14:08:12','2025-11-22 14:08:12',NULL),(5,'ece41c17-9a73-451d-80b0-b0bfd5b1bdaa','Guest User','guest@example.com','scrypt:32768:8:1$GPj8Ewwvsogf28pO$700442b5eba68812a0db69dcb2b80f6dc024cde40d0dfbebdea63f5380564148d0a4465395a3d536515854cef0fcea2907057a37766df4bd4fa9f9892692d7e6','2025-11-22 14:08:12','2025-11-22 14:08:12',NULL);
/*!40000 ALTER TABLE `users` ENABLE KEYS */;
UNLOCK TABLES;
/*!40103 SET TIME_ZONE=@OLD_TIME_ZONE */;

/*!40101 SET SQL_MODE=@OLD_SQL_MODE */;
/*!40014 SET FOREIGN_KEY_CHECKS=@OLD_FOREIGN_KEY_CHECKS */;
/*!40014 SET UNIQUE_CHECKS=@OLD_UNIQUE_CHECKS */;
/*!40101 SET CHARACTER_SET_CLIENT=@OLD_CHARACTER_SET_CLIENT */;
/*!40101 SET CHARACTER_SET_RESULTS=@OLD_CHARACTER_SET_RESULTS */;
/*!40101 SET COLLATION_CONNECTION=@OLD_COLLATION_CONNECTION */;
/*!40111 SET SQL_NOTES=@OLD_SQL_NOTES */;

-- Dump completed on 2025-11-22 22:25:28
