DROP DATABASE IF EXISTS `topic3_hw05`;
CREATE DATABASE `topic3_hw05`;
USE `topic3_hw05`;

CREATE TABLE `categories` (
    `id` INT PRIMARY KEY,
    `name` VARCHAR(255) NOT NULL,
    `description` TEXT
);

CREATE TABLE `customers` (
    `id` INT PRIMARY KEY,
    `name` VARCHAR(255) NOT NULL,
    `contact` VARCHAR(255),
    `address` VARCHAR(255),
    `city` VARCHAR(255),
    `postal_code` VARCHAR(50),
    `country` VARCHAR(100)
);

CREATE TABLE `employees` (
    `employee_id` INT PRIMARY KEY,
    `last_name` VARCHAR(255) NOT NULL,
    `first_name` VARCHAR(255) NOT NULL,
    `birthdate` DATE,
    `photo` VARCHAR(255),
    `notes` TEXT
);

CREATE TABLE `suppliers` (
    `id` INT PRIMARY KEY,
    `name` VARCHAR(255) NOT NULL,
    `contact` VARCHAR(255),
    `address` VARCHAR(255),
    `city` VARCHAR(255),
    `postal_code` VARCHAR(50),
    `country` VARCHAR(100),
    `phone` VARCHAR(100)
);

CREATE TABLE `shippers` (
    `id` INT PRIMARY KEY,
    `name` VARCHAR(255) NOT NULL,
    `phone` VARCHAR(100)
);

CREATE TABLE `products` (
    `id` INT PRIMARY KEY,
    `name` VARCHAR(255) NOT NULL,
    `supplier_id` INT NOT NULL,
    `category_id` INT NOT NULL,
    `unit` VARCHAR(255),
    `price` FLOAT,
    CONSTRAINT `fk_products_supplier`
        FOREIGN KEY (`supplier_id`) REFERENCES `suppliers`(`id`),
    CONSTRAINT `fk_products_category`
        FOREIGN KEY (`category_id`) REFERENCES `categories`(`id`)
);

CREATE TABLE `orders` (
    `id` INT PRIMARY KEY,
    `customer_id` INT NOT NULL,
    `employee_id` INT NOT NULL,
    `date` DATE NOT NULL,
    `shipper_id` INT NOT NULL,
    CONSTRAINT `fk_orders_customer`
        FOREIGN KEY (`customer_id`) REFERENCES `customers`(`id`),
    CONSTRAINT `fk_orders_employee`
        FOREIGN KEY (`employee_id`) REFERENCES `employees`(`employee_id`),
    CONSTRAINT `fk_orders_shipper`
        FOREIGN KEY (`shipper_id`) REFERENCES `shippers`(`id`)
);

CREATE TABLE `order_details` (
    `id` INT PRIMARY KEY,
    `order_id` INT NOT NULL,
    `product_id` INT NOT NULL,
    `quantity` INT NOT NULL,
    CONSTRAINT `fk_order_details_order`
        FOREIGN KEY (`order_id`) REFERENCES `orders`(`id`),
    CONSTRAINT `fk_order_details_product`
        FOREIGN KEY (`product_id`) REFERENCES `products`(`id`)
);
