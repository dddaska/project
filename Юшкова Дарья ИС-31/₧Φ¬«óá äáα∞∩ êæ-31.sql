-- phpMyAdmin SQL Dump
-- version 4.4.15.10
-- https://www.phpmyadmin.net
--
-- Хост: localhost
-- Время создания: Фев 21 2026 г., 01:38
-- Версия сервера: 5.6.45
-- Версия PHP: 7.2.20

SET SQL_MODE = "NO_AUTO_VALUE_ON_ZERO";
SET time_zone = "+00:00";


/*!40101 SET @OLD_CHARACTER_SET_CLIENT=@@CHARACTER_SET_CLIENT */;
/*!40101 SET @OLD_CHARACTER_SET_RESULTS=@@CHARACTER_SET_RESULTS */;
/*!40101 SET @OLD_COLLATION_CONNECTION=@@COLLATION_CONNECTION */;
/*!40101 SET NAMES utf8mb4 */;

--
-- База данных: `hatka
--

-- --------------------------------------------------------

--
-- Структура таблицы `conclude an agreement`
--

CREATE TABLE IF NOT EXISTS `conclude an agreement` (
  `id_student` int(11) unsigned NOT NULL,
  `id_lease_agreement` int(11) unsigned NOT NULL
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_unicode_ci;

-- --------------------------------------------------------

--
-- Структура таблицы `concludes`
--

CREATE TABLE IF NOT EXISTS `concludes` (
  `id_landlord` int(11) unsigned NOT NULL,
  `id_lease_agreement` int(11) unsigned NOT NULL
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_unicode_ci;

-- --------------------------------------------------------

--
-- Структура таблицы `Housing`
--

CREATE TABLE IF NOT EXISTS `Housing` (
  `id` int(11) unsigned NOT NULL COMMENT 'id жилья',
  `address` varchar(255) COLLATE utf8mb4_unicode_ci NOT NULL COMMENT 'адрес',
  `status` enum('available','rented','maintenance') CHARACTER SET utf8mb4 NOT NULL COMMENT 'статус',
  `photo` mediumblob COMMENT 'фото',
  `price_per_month` decimal(10,2) unsigned NOT NULL COMMENT 'цена за месяц',
  `conveniences` set('cupboard','wi-fi','air conditioner','bed','bed linen','microwave','work desk','TV','dishwasher') CHARACTER SET utf8mb4 DEFAULT NULL COMMENT 'удобства',
  `description` text CHARACTER SET utf8mb4 COMMENT 'описание',
  `housing_area` decimal(5,2) unsigned DEFAULT NULL COMMENT 'площадь',
  `type_of_housing` enum('apartment','house','studio','room') CHARACTER SET utf8mb4 DEFAULT NULL COMMENT 'тип жилья',
  `landlord_id` int(10) unsigned NOT NULL COMMENT 'id арендодателя'
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_unicode_ci;

-- --------------------------------------------------------

--
-- Структура таблицы `Landlord`
--

CREATE TABLE IF NOT EXISTS `Landlord` (
  `id` int(11) unsigned NOT NULL COMMENT 'id арендодателя',
  `full_name` varchar(50) COLLATE utf8mb4_unicode_ci DEFAULT NULL COMMENT 'ФИО',
  `phone_number` varchar(15) COLLATE utf8mb4_unicode_ci DEFAULT NULL COMMENT 'номер телефона',
  `email` varchar(50) COLLATE utf8mb4_unicode_ci DEFAULT NULL COMMENT 'почта',
  `activity_status` enum('active','inactive','blocked') COLLATE utf8mb4_unicode_ci NOT NULL COMMENT 'статус активности',
  `registration_date` date NOT NULL COMMENT 'дата регистрации',
  `rating` decimal(3,2) unsigned DEFAULT NULL COMMENT 'рейтинг'
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_unicode_ci;

-- --------------------------------------------------------

--
-- Структура таблицы `Lawyer`
--

CREATE TABLE IF NOT EXISTS `Lawyer` (
  `id` int(11) unsigned NOT NULL COMMENT 'id юриста',
  `full_name` varchar(100) COLLATE utf8mb4_unicode_ci NOT NULL COMMENT 'ФИО',
  `phone_number` varchar(50) COLLATE utf8mb4_unicode_ci DEFAULT NULL COMMENT 'номер телефона',
  `email` varchar(100) COLLATE utf8mb4_unicode_ci NOT NULL COMMENT 'почта',
  `activity_status` int(11) NOT NULL COMMENT 'статус активности',
  `license_number` varchar(100) COLLATE utf8mb4_unicode_ci NOT NULL COMMENT 'номер лицензии'
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_unicode_ci;

-- --------------------------------------------------------

--
-- Структура таблицы `Lease agreement`
--

CREATE TABLE IF NOT EXISTS `Lease agreement` (
  `id` int(11) unsigned NOT NULL COMMENT 'id договора',
  `start_date` date NOT NULL COMMENT 'дата начала',
  `end_date` date NOT NULL COMMENT 'дата окончания',
  `status` enum('active','terminated') COLLATE utf8mb4_unicode_ci DEFAULT NULL COMMENT 'статус',
  `date_of_signing` date NOT NULL COMMENT 'дата подписания',
  `monthly_fee` decimal(10,2) unsigned NOT NULL COMMENT 'месячная плата',
  `agreement_file_url` varchar(255) CHARACTER SET utf8mb4 DEFAULT NULL COMMENT 'файл договора url'
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_unicode_ci;

-- --------------------------------------------------------

--
-- Структура таблицы `oversees`
--

CREATE TABLE IF NOT EXISTS `oversees` (
  `id_lawyer` int(11) unsigned NOT NULL,
  `id_lease_agreement` int(11) unsigned NOT NULL
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_unicode_ci;

-- --------------------------------------------------------

--
-- Структура таблицы `Payment system`
--

CREATE TABLE IF NOT EXISTS `Payment system` (
  `id` int(11) unsigned NOT NULL COMMENT 'id платежной системы',
  `type` varchar(50) CHARACTER SET utf8mb4 NOT NULL COMMENT 'тип',
  `status` enum('pending','completed','failed') CHARACTER SET utf8mb4 NOT NULL DEFAULT 'pending' COMMENT 'статус',
  `amount` decimal(10,2) unsigned NOT NULL COMMENT 'сумма, руб',
  `date_of_expected_payment` date NOT NULL COMMENT 'дата предполагаемой оплаты',
  `date_of_actual_payment` date DEFAULT NULL COMMENT 'дата фактической оплаты',
  `receipt_url` varchar(255) CHARACTER SET utf8 DEFAULT NULL COMMENT 'квитанция url'
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_unicode_ci;

-- --------------------------------------------------------

--
-- Структура таблицы `places`
--

CREATE TABLE IF NOT EXISTS `places` (
  `id_landlord` int(11) unsigned NOT NULL,
  `id_housing` int(11) unsigned NOT NULL
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_unicode_ci;

-- --------------------------------------------------------

--
-- Структура таблицы `receives`
--

CREATE TABLE IF NOT EXISTS `receives` (
  `id_landlord` int(11) unsigned NOT NULL,
  `id_response` int(11) unsigned NOT NULL
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_unicode_ci;

-- --------------------------------------------------------

--
-- Структура таблицы `relies on`
--

CREATE TABLE IF NOT EXISTS `relies on` (
  `id_lawyer` int(11) unsigned NOT NULL,
  `id_contract_template` int(11) unsigned NOT NULL
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_unicode_ci;

-- --------------------------------------------------------

--
-- Структура таблицы `Rental application`
--

CREATE TABLE IF NOT EXISTS `Rental application` (
  `id` int(11) unsigned NOT NULL COMMENT 'id заявки',
  `desired_arrival_date` date NOT NULL COMMENT 'желаемая дата заезда',
  `desired_departure_date` date NOT NULL COMMENT 'желаемая дата выезда',
  `date_of_submission` date NOT NULL COMMENT 'дата подачи',
  `messages_to_the_landlord` text CHARACTER SET utf8mb4 COMMENT 'сообщения арендодателю',
  `status` enum('pending','accepted','rejected') CHARACTER SET utf8mb4 NOT NULL DEFAULT 'pending' COMMENT 'статус'
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_unicode_ci;

-- --------------------------------------------------------

--
-- Структура таблицы `Response`
--

CREATE TABLE IF NOT EXISTS `Response` (
  `id` int(11) unsigned NOT NULL COMMENT 'id отзыва',
  `review_text` text CHARACTER SET utf8mb4 COMMENT 'текст отзыва',
  `moderation_status` enum('pending','approved','rejected') COLLATE utf8mb4_unicode_ci NOT NULL DEFAULT 'pending' COMMENT 'статус модерации',
  `date_of_creation` date NOT NULL COMMENT 'дата создания',
  `rating` enum('1','2','3','4','5') COLLATE utf8mb4_unicode_ci DEFAULT NULL COMMENT 'рейтинг'
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_unicode_ci;

-- --------------------------------------------------------

--
-- Структура таблицы `Student`
--

CREATE TABLE IF NOT EXISTS `Student` (
  `id` int(11) unsigned NOT NULL COMMENT 'id студента',
  `full_name` varchar(100) COLLATE utf8mb4_unicode_ci NOT NULL COMMENT 'ФИО',
  `phone_number` varchar(20) COLLATE utf8mb4_unicode_ci NOT NULL COMMENT 'номер телефона',
  `email` varchar(100) COLLATE utf8mb4_unicode_ci NOT NULL COMMENT 'почта',
  `activity_status` enum('active','inactive','blocked') COLLATE utf8mb4_unicode_ci NOT NULL COMMENT 'статус активности',
  `registration_date` date NOT NULL COMMENT 'дата регистрации',
  `university` varchar(255) COLLATE utf8mb4_unicode_ci DEFAULT NULL COMMENT 'ВУЗ'
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_unicode_ci;

-- --------------------------------------------------------

--
-- Структура таблицы `submits an application`
--

CREATE TABLE IF NOT EXISTS `submits an application` (
  `id_student` int(11) unsigned NOT NULL,
  `id_rental_application` int(11) unsigned NOT NULL
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_unicode_ci;

-- --------------------------------------------------------

--
-- Структура таблицы `uses`
--

CREATE TABLE IF NOT EXISTS `uses` (
  `id_student` int(11) unsigned NOT NULL,
  `id_payment_system` int(11) unsigned NOT NULL
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_unicode_ci;

-- --------------------------------------------------------

--
-- Структура таблицы `Сontract template`
--

CREATE TABLE IF NOT EXISTS `Сontract template` (
  `id` int(11) unsigned NOT NULL COMMENT 'id шаблона',
  `title` varchar(255) CHARACTER SET utf8mb4 NOT NULL COMMENT 'название',
  `version` varchar(20) CHARACTER SET utf8mb4 NOT NULL COMMENT 'версия',
  `date_of_creation` date NOT NULL COMMENT 'дата создания',
  `status` enum('active','inactive','draft') CHARACTER SET utf8mb4 NOT NULL DEFAULT 'draft' COMMENT 'статус',
  `id_lowyer` int(10) unsigned DEFAULT NULL COMMENT 'id юриста'
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_unicode_ci;

--
-- Индексы сохранённых таблиц
--

--
-- Индексы таблицы `conclude an agreement`
--
ALTER TABLE `conclude an agreement`
  ADD PRIMARY KEY (`id_student`,`id_lease_agreement`),
  ADD KEY `id_student` (`id_student`,`id_lease_agreement`);

--
-- Индексы таблицы `concludes`
--
ALTER TABLE `concludes`
  ADD PRIMARY KEY (`id_landlord`,`id_lease_agreement`),
  ADD KEY `id_lease_agreement` (`id_lease_agreement`),
  ADD KEY `id_landlord` (`id_landlord`,`id_lease_agreement`);

--
-- Индексы таблицы `Housing`
--
ALTER TABLE `Housing`
  ADD PRIMARY KEY (`id`),
  ADD KEY `landlord_id` (`landlord_id`),
  ADD KEY `id` (`id`);

--
-- Индексы таблицы `Landlord`
--
ALTER TABLE `Landlord`
  ADD PRIMARY KEY (`id`),
  ADD KEY `phone_number` (`phone_number`),
  ADD KEY `email` (`email`),
  ADD KEY `id` (`id`);

--
-- Индексы таблицы `Lawyer`
--
ALTER TABLE `Lawyer`
  ADD PRIMARY KEY (`id`),
  ADD UNIQUE KEY `email` (`email`),
  ADD UNIQUE KEY `license_number` (`license_number`),
  ADD KEY `id` (`id`);

--
-- Индексы таблицы `Lease agreement`
--
ALTER TABLE `Lease agreement`
  ADD PRIMARY KEY (`id`),
  ADD KEY `id` (`id`);

--
-- Индексы таблицы `oversees`
--
ALTER TABLE `oversees`
  ADD PRIMARY KEY (`id_lawyer`,`id_lease_agreement`),
  ADD KEY `id_lease_agreement` (`id_lease_agreement`),
  ADD KEY `id_lawyer` (`id_lawyer`,`id_lease_agreement`);

--
-- Индексы таблицы `Payment system`
--
ALTER TABLE `Payment system`
  ADD PRIMARY KEY (`id`),
  ADD KEY `id` (`id`);

--
-- Индексы таблицы `places`
--
ALTER TABLE `places`
  ADD PRIMARY KEY (`id_landlord`,`id_housing`),
  ADD KEY `id_housing` (`id_housing`),
  ADD KEY `id_landlord` (`id_landlord`,`id_housing`);

--
-- Индексы таблицы `receives`
--
ALTER TABLE `receives`
  ADD PRIMARY KEY (`id_landlord`,`id_response`),
  ADD KEY `id_response` (`id_response`),
  ADD KEY `id_landlord` (`id_landlord`,`id_response`);

--
-- Индексы таблицы `relies on`
--
ALTER TABLE `relies on`
  ADD PRIMARY KEY (`id_lawyer`,`id_contract_template`),
  ADD KEY `id_lawyer` (`id_lawyer`,`id_contract_template`);

--
-- Индексы таблицы `Rental application`
--
ALTER TABLE `Rental application`
  ADD PRIMARY KEY (`id`),
  ADD KEY `id` (`id`),
  ADD KEY `id_2` (`id`);

--
-- Индексы таблицы `Response`
--
ALTER TABLE `Response`
  ADD PRIMARY KEY (`id`),
  ADD KEY `id` (`id`);

--
-- Индексы таблицы `Student`
--
ALTER TABLE `Student`
  ADD PRIMARY KEY (`id`),
  ADD UNIQUE KEY `email` (`email`),
  ADD KEY `id` (`id`);

--
-- Индексы таблицы `submits an application`
--
ALTER TABLE `submits an application`
  ADD PRIMARY KEY (`id_student`,`id_rental_application`),
  ADD KEY `id_student` (`id_student`,`id_rental_application`);

--
-- Индексы таблицы `uses`
--
ALTER TABLE `uses`
  ADD PRIMARY KEY (`id_student`,`id_payment_system`),
  ADD KEY `id_student` (`id_student`,`id_payment_system`),
  ADD KEY `id_payment_system` (`id_payment_system`);

--
-- Индексы таблицы `Сontract template`
--
ALTER TABLE `Сontract template`
  ADD PRIMARY KEY (`id`),
  ADD KEY `id_lowyer` (`id_lowyer`),
  ADD KEY `id` (`id`);

--
-- AUTO_INCREMENT для сохранённых таблиц
--

--
-- AUTO_INCREMENT для таблицы `Housing`
--
ALTER TABLE `Housing`
  MODIFY `id` int(11) unsigned NOT NULL AUTO_INCREMENT COMMENT 'id жилья';
--
-- AUTO_INCREMENT для таблицы `Landlord`
--
ALTER TABLE `Landlord`
  MODIFY `id` int(11) unsigned NOT NULL AUTO_INCREMENT COMMENT 'id арендодателя';
--
-- AUTO_INCREMENT для таблицы `Lawyer`
--
ALTER TABLE `Lawyer`
  MODIFY `id` int(11) unsigned NOT NULL AUTO_INCREMENT COMMENT 'id юриста';
--
-- AUTO_INCREMENT для таблицы `Lease agreement`
--
ALTER TABLE `Lease agreement`
  MODIFY `id` int(11) unsigned NOT NULL AUTO_INCREMENT COMMENT 'id договора';
--
-- AUTO_INCREMENT для таблицы `Payment system`
--
ALTER TABLE `Payment system`
  MODIFY `id` int(11) unsigned NOT NULL AUTO_INCREMENT COMMENT 'id платежной системы';
--
-- AUTO_INCREMENT для таблицы `Rental application`
--
ALTER TABLE `Rental application`
  MODIFY `id` int(11) unsigned NOT NULL AUTO_INCREMENT COMMENT 'id заявки';
--
-- AUTO_INCREMENT для таблицы `Response`
--
ALTER TABLE `Response`
  MODIFY `id` int(11) unsigned NOT NULL AUTO_INCREMENT COMMENT 'id отзыва';
--
-- AUTO_INCREMENT для таблицы `Student`
--
ALTER TABLE `Student`
  MODIFY `id` int(11) unsigned NOT NULL AUTO_INCREMENT COMMENT 'id студента';
--
-- AUTO_INCREMENT для таблицы `Сontract template`
--
ALTER TABLE `Сontract template`
  MODIFY `id` int(11) unsigned NOT NULL AUTO_INCREMENT COMMENT 'id шаблона';
--
-- Ограничения внешнего ключа сохраненных таблиц
--

--
-- Ограничения внешнего ключа таблицы `conclude an agreement`
--
ALTER TABLE `conclude an agreement`
  ADD CONSTRAINT `conclude an agreement_ibfk_1` FOREIGN KEY (`id_student`) REFERENCES `Student` (`id`) ON DELETE CASCADE;

--
-- Ограничения внешнего ключа таблицы `concludes`
--
ALTER TABLE `concludes`
  ADD CONSTRAINT `concludes_ibfk_1` FOREIGN KEY (`id_landlord`) REFERENCES `Landlord` (`id`) ON DELETE CASCADE,
  ADD CONSTRAINT `concludes_ibfk_2` FOREIGN KEY (`id_lease_agreement`) REFERENCES `Lease agreement` (`id`) ON DELETE CASCADE;

--
-- Ограничения внешнего ключа таблицы `oversees`
--
ALTER TABLE `oversees`
  ADD CONSTRAINT `oversees_ibfk_1` FOREIGN KEY (`id_lawyer`) REFERENCES `Lawyer` (`id`) ON DELETE CASCADE,
  ADD CONSTRAINT `oversees_ibfk_2` FOREIGN KEY (`id_lease_agreement`) REFERENCES `Lease agreement` (`id`) ON DELETE CASCADE;

--
-- Ограничения внешнего ключа таблицы `places`
--
ALTER TABLE `places`
  ADD CONSTRAINT `places_ibfk_1` FOREIGN KEY (`id_housing`) REFERENCES `Housing` (`id`) ON DELETE CASCADE,
  ADD CONSTRAINT `places_ibfk_2` FOREIGN KEY (`id_landlord`) REFERENCES `Landlord` (`id`) ON DELETE CASCADE;

--
-- Ограничения внешнего ключа таблицы `receives`
--
ALTER TABLE `receives`
  ADD CONSTRAINT `receives_ibfk_2` FOREIGN KEY (`id_landlord`) REFERENCES `Landlord` (`id`) ON DELETE CASCADE,
  ADD CONSTRAINT `receives_ibfk_3` FOREIGN KEY (`id_response`) REFERENCES `Response` (`id`) ON DELETE CASCADE;

--
-- Ограничения внешнего ключа таблицы `relies on`
--
ALTER TABLE `relies on`
  ADD CONSTRAINT `relies on_ibfk_1` FOREIGN KEY (`id_lawyer`) REFERENCES `Lawyer` (`id`) ON DELETE CASCADE;

--
-- Ограничения внешнего ключа таблицы `submits an application`
--
ALTER TABLE `submits an application`
  ADD CONSTRAINT `submits an application_ibfk_1` FOREIGN KEY (`id_student`) REFERENCES `Student` (`id`) ON DELETE CASCADE;

--
-- Ограничения внешнего ключа таблицы `uses`
--
ALTER TABLE `uses`
  ADD CONSTRAINT `uses_ibfk_1` FOREIGN KEY (`id_student`) REFERENCES `Student` (`id`) ON DELETE CASCADE,
  ADD CONSTRAINT `uses_ibfk_2` FOREIGN KEY (`id_payment_system`) REFERENCES `Payment system` (`id`) ON DELETE CASCADE;

/*!40101 SET CHARACTER_SET_CLIENT=@OLD_CHARACTER_SET_CLIENT */;
/*!40101 SET CHARACTER_SET_RESULTS=@OLD_CHARACTER_SET_RESULTS */;
/*!40101 SET COLLATION_CONNECTION=@OLD_COLLATION_CONNECTION */;
