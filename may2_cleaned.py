import sqlite3
import pandas as pd
import pickle

# ---------- SQL DATA ----------
sql_script = """
CREATE TABLE orders_new (
    order_id TEXT PRIMARY KEY,
    order_date DATE,
    city TEXT,
    state TEXT,
    locality TEXT,
    pincode INTEGER,
    sales_channel TEXT,
    customer_segment TEXT,
    product_category TEXT,
    payment_method TEXT,
    order_amount REAL,
    potential_revenue REAL,
    actual_revenue REAL,
    revenue_loss REAL,
    discount_percent INTEGER,
    promised_delivery_days INTEGER,
    actual_delivery_days INTEGER,
    delivery_delay_days INTEGER,
    order_status TEXT,
    cancelled_flag INTEGER,
    cancellation_reason TEXT
);

INSERT INTO orders_new VALUES
('HYDORD0001','2026-03-23','Hyderabad','Telangana','Kondapur',500084,'App','New','Home & Kitchen','UPI',9069.55,9069.55,9069.55,0.0,20,2,2,0,'Delivered',0,NULL),
('HYDORD0002','2026-01-05','Hyderabad','Telangana','Gachibowli',500032,'App','New','Pharmacy','Cash on Delivery',2557.09,2557.09,0.0,2557.09,20,2,NULL,NULL,'Cancelled',1,'Address not serviceable'),
('HYDORD0003','2026-04-14','Hyderabad','Telangana','Gachibowli',500032,'App','Premium','Fashion','Credit Card',6243.28,6243.28,0.0,6243.28,25,2,NULL,NULL,'Cancelled',1,'Duplicate order'),
('HYDORD0004','2026-02-15','Hyderabad','Telangana','Manikonda',500089,'App','Regular','Groceries','Credit Card',1050.29,1050.29,1050.29,0.0,20,7,8,1,'Delivered',0,NULL),
('HYDORD0005','2026-03-21','Hyderabad','Telangana','Manikonda',500089,'App','Regular','Electronics','UPI',4731.58,4731.58,4731.58,0.0,12,3,3,0,'Delivered',0,NULL),
('HYDORD0006','2026-02-28','Hyderabad','Telangana','Manikonda',500089,'App','New','Mobile Accessories','UPI',3004.15,3004.15,3004.15,0.0,5,6,6,0,'Returned',0,NULL),
('HYDORD0007','2026-03-23','Hyderabad','Telangana','Dilsukhnagar',500060,'Website','New','Mobile Accessories','Debit Card',386.43,386.43,386.43,0.0,12,2,4,2,'Returned',0,NULL),
('HYDORD0008','2026-03-14','Hyderabad','Telangana','Secunderabad',500003,'Marketplace','New','Books','UPI',623.81,623.81,623.81,0.0,8,3,4,1,'Delivered',0,NULL),
('HYDORD0009','2026-02-24','Hyderabad','Telangana','Nallagandla',500019,'App','Regular','Fashion','Cash on Delivery',1157.89,1157.89,1157.89,0.0,10,1,3,2,'Delivered',0,NULL),
('HYDORD0010','2026-02-19','Hyderabad','Telangana','Nallagandla',500019,'Marketplace','Regular','Books','Cash on Delivery',218.37,218.37,218.37,0.0,2,6,7,1,'Delivered',0,NULL),
('HYDORD0011','2026-02-13','Hyderabad','Telangana','Kondapur',500084,'Marketplace','Regular','Fashion','UPI',2080.33,2080.33,2080.33,0.0,10,6,6,0,'Delivered',0,NULL),
('HYDORD0012','2026-02-08','Hyderabad','Telangana','Uppal',500039,'App','Regular','Fashion','UPI',6034.6,6034.6,6034.6,0.0,0,7,8,1,'Delivered',0,NULL),
('HYDORD0013','2026-01-15','Hyderabad','Telangana','Manikonda',500089,'App','Premium','Home & Kitchen','UPI',1589.95,1589.95,1589.95,0.0,18,4,4,0,'Delivered',0,NULL),
('HYDORD0014','2026-03-10','Hyderabad','Telangana','Kukatpally',500072,'App','New','Books','Net Banking',1170.55,1170.55,1170.55,0.0,8,3,3,0,'Delivered',0,NULL),
('HYDORD0015','2026-02-21','Hyderabad','Telangana','Manikonda',500089,'App','Regular','Appliances','UPI',2309.03,2309.03,0.0,2309.03,12,2,NULL,NULL,'Cancelled',1,'Customer changed mind'),
('HYDORD0016','2026-01-30','Hyderabad','Telangana','HITEC City',500081,'App','Corporate','Mobile Accessories','UPI',1160.51,1160.51,1160.51,0.0,5,4,7,3,'Returned',0,NULL),
('HYDORD0017','2026-02-22','Hyderabad','Telangana','Banjara Hills',500034,'App','New','Beauty & Personal Care','UPI',554.6,554.6,554.6,0.0,5,6,5,0,'Delivered',0,NULL),
('HYDORD0018','2026-02-13','Hyderabad','Telangana','Kondapur',500084,'App','New','Pharmacy','Cash on Delivery',1892.33,1892.33,1892.33,0.0,2,2,5,3,'Delivered',0,NULL),
('HYDORD0019','2026-04-20','Hyderabad','Telangana','Dilsukhnagar',500060,'Marketplace','New','Appliances','Debit Card',22338.44,22338.44,22338.44,0.0,10,6,8,2,'Delivered',0,NULL),
('HYDORD0020','2026-01-28','Hyderabad','Telangana','Nallagandla',500019,'Marketplace','Corporate','Fashion','UPI',5204.42,5204.42,5204.42,0.0,35,3,4,1,'Delivered',0,NULL),
('HYDORD0021','2026-04-04','Hyderabad','Telangana','Dilsukhnagar',500060,'App','Regular','Books','UPI',1126.69,1126.69,1126.69,0.0,20,7,6,0,'Delivered',0,NULL),
('HYDORD0022','2026-01-08','Hyderabad','Telangana','Madhapur',500081,'App','Regular','Appliances','Net Banking',14089.45,14089.45,14089.45,0.0,10,1,1,0,'Delivered',0,NULL),
('HYDORD0023','2026-03-28','Hyderabad','Telangana','Jubilee Hills',500033,'Website','Regular','Baby Care','UPI',3137.85,3137.85,3137.85,0.0,20,4,5,1,'Delivered',0,NULL),
('HYDORD0024','2026-01-27','Hyderabad','Telangana','Secunderabad',500003,'Website','New','Beauty & Personal Care','UPI',4666.39,4666.39,4666.39,0.0,5,3,2,0,'Delivered',0,NULL),
('HYDORD0025','2026-03-14','Hyderabad','Telangana','Kondapur',500084,'App','New','Pharmacy','Cash on Delivery',494.21,494.21,494.21,0.0,8,3,4,1,'Returned',0,NULL),
('HYDORD0026','2026-03-11','Hyderabad','Telangana','Ameerpet',500038,'Website','Regular','Appliances','UPI',17854.01,17854.01,0.0,17854.01,10,3,NULL,NULL,'Cancelled',1,'Duplicate order'),
('HYDORD0027','2026-04-06','Hyderabad','Telangana','Dilsukhnagar',500060,'Website','New','Home & Kitchen','Cash on Delivery',7866.89,7866.89,0.0,7866.89,10,2,NULL,NULL,'Cancelled',1,'Customer changed mind'),
('HYDORD0028','2026-01-12','Hyderabad','Telangana','Financial District',500032,'Website','Premium','Groceries','UPI',834.62,834.62,834.62,0.0,18,4,6,2,'Delivered',0,NULL),
('HYDORD0029','2026-01-15','Hyderabad','Telangana','HITEC City',500081,'Marketplace','Corporate','Fashion','Cash on Delivery',1388.56,1388.56,1388.56,0.0,10,4,NULL,NULL,'In Transit',0,NULL),
('HYDORD0030','2026-04-12','Hyderabad','Telangana','Madhapur',500081,'Website','Corporate','Pharmacy','Credit Card',2237.59,2237.59,2237.59,0.0,15,3,3,0,'Delivered',0,NULL),
('HYDORD0031','2026-01-31','Hyderabad','Telangana','Miyapur',500049,'App','Corporate','Fashion','Debit Card',2493.11,2493.11,2493.11,0.0,30,4,NULL,NULL,'In Transit',0,NULL),
('HYDORD0032','2026-04-11','Hyderabad','Telangana','Kondapur',500084,'App','Regular','Groceries','Debit Card',1201.56,1201.56,1201.56,0.0,10,5,NULL,NULL,'In Transit',0,NULL),
('HYDORD0033','2026-03-26','Hyderabad','Telangana','Banjara Hills',500034,'Marketplace','Regular','Home & Kitchen','Debit Card',7948.74,7948.74,7948.74,0.0,15,3,4,1,'Delivered',0,NULL),
('HYDORD0034','2026-01-15','Hyderabad','Telangana','Begumpet',500016,'Website','New','Home & Kitchen','UPI',9586.64,9586.64,9586.64,0.0,15,3,3,0,'Delivered',0,NULL),
('HYDORD0035','2026-03-15','Hyderabad','Telangana','Banjara Hills',500034,'Marketplace','New','Beauty & Personal Care','UPI',3681.32,3681.32,3681.32,0.0,15,3,4,1,'Delivered',0,NULL),
('HYDORD0036','2026-03-27','Hyderabad','Telangana','Secunderabad',500003,'App','Regular','Electronics','Credit Card',18039.91,18039.91,18039.91,0.0,20,3,4,1,'Delivered',0,NULL),
('HYDORD0037','2026-01-25','Hyderabad','Telangana','Financial District',500032,'Marketplace','Regular','Beauty & Personal Care','Credit Card',1714.46,1714.46,1714.46,0.0,0,4,NULL,NULL,'In Transit',0,NULL),
('HYDORD0038','2026-02-25','Hyderabad','Telangana','Secunderabad',500003,'App','Regular','Books','Credit Card',1735.73,1735.73,1735.73,0.0,5,5,5,0,'Delivered',0,NULL),
('HYDORD0039','2026-03-26','Hyderabad','Telangana','Secunderabad',500003,'App','New','Pharmacy','Credit Card',336.71,336.71,336.71,0.0,8,2,5,3,'Delivered',0,NULL),
('HYDORD0040','2026-04-09','Hyderabad','Telangana','HITEC City',500081,'Website','Regular','Baby Care','UPI',1972.5,1972.5,1972.5,0.0,0,3,3,0,'Delivered',0,NULL),
('HYDORD0041','2026-01-29','Hyderabad','Telangana','Miyapur',500049,'App','Premium','Appliances','Cash on Delivery',4736.88,4736.88,4736.88,0.0,10,6,9,3,'Delivered',0,NULL),
('HYDORD0042','2026-03-13','Hyderabad','Telangana','Secunderabad',500003,'Website','Corporate','Books','Cash on Delivery',1528.91,1528.91,1528.91,0.0,20,3,6,3,'Delivered',0,NULL),
('HYDORD0043','2026-04-06','Hyderabad','Telangana','LB Nagar',500074,'App','Regular','Pharmacy','Debit Card',1970.32,1970.32,1970.32,0.0,8,5,6,1,'Delivered',0,NULL),
('HYDORD0044','2026-04-02','Hyderabad','Telangana','Ameerpet',500038,'App','New','Mobile Accessories','UPI',1232.86,1232.86,0.0,1232.86,5,2,NULL,NULL,'Cancelled',1,'Price found lower elsewhere'),
('HYDORD0045','2026-02-12','Hyderabad','Telangana','Dilsukhnagar',500060,'App','Regular','Groceries','UPI',1430.55,1430.55,1430.55,0.0,0,6,8,2,'Delivered',0,NULL),
('HYDORD0046','2026-02-15','Hyderabad','Telangana','Ameerpet',500038,'Website','Premium','Beauty & Personal Care','Cash on Delivery',4519.71,4519.71,4519.71,0.0,35,5,5,0,'Returned',0,NULL),
('HYDORD0047','2026-02-19','Hyderabad','Telangana','Secunderabad',500003,'Marketplace','Regular','Beauty & Personal Care','Credit Card',4909.39,4909.39,4909.39,0.0,0,6,8,2,'Delivered',0,NULL),
('HYDORD0048','2026-03-26','Hyderabad','Telangana','Gachibowli',500032,'App','New','Beauty & Personal Care','UPI',2081.79,2081.79,2081.79,0.0,15,1,NULL,NULL,'In Transit',0,NULL),
('HYDORD0049','2026-04-08','Hyderabad','Telangana','Nallagandla',500019,'App','New','Beauty & Personal Care','UPI',2835.27,2835.27,2835.27,0.0,25,1,1,0,'Delivered',0,NULL),
('HYDORD0050','2026-04-10','Hyderabad','Telangana','Madhapur',500081,'App','Premium','Pharmacy','UPI',698.08,698.08,698.08,0.0,2,2,2,0,'Delivered',0,NULL),
('HYDORD0051','2026-02-02','Hyderabad','Telangana','Manikonda',500089,'Website','New','Baby Care','Wallet',1439.04,1439.04,1439.04,0.0,10,5,5,0,'Delivered',0,NULL),
('HYDORD0052','2026-02-09','Hyderabad','Telangana','Nallagandla',500019,'Website','Regular','Pharmacy','UPI',611.75,611.75,611.75,0.0,10,4,4,0,'Delivered',0,NULL),
('HYDORD0053','2026-03-14','Hyderabad','Telangana','Madhapur',500081,'App','Regular','Beauty & Personal Care','Credit Card',359.47,359.47,0.0,359.47,30,4,NULL,NULL,'Cancelled',1,'High delivery ETA'),
('HYDORD0054','2026-03-23','Hyderabad','Telangana','Narsingi',500075,'App','Premium','Beauty & Personal Care','UPI',3194.79,3194.79,3194.79,0.0,35,4,7,3,'Delivered',0,NULL),
('HYDORD0055','2026-04-04','Hyderabad','Telangana','Begumpet',500016,'App','Regular','Pharmacy','Debit Card',1115.72,1115.72,1115.72,0.0,18,6,NULL,NULL,'In Transit',0,NULL),
('HYDORD0056','2026-03-05','Hyderabad','Telangana','Secunderabad',500003,'App','New','Pharmacy','UPI',2366.35,2366.35,2366.35,0.0,10,3,2,0,'Delivered',0,NULL),
('HYDORD0057','2026-01-25','Hyderabad','Telangana','HITEC City',500081,'Website','New','Beauty & Personal Care','Cash on Delivery',3335.74,3335.74,3335.74,0.0,35,4,7,3,'Delivered',0,NULL),
('HYDORD0058','2026-01-12','Hyderabad','Telangana','Ameerpet',500038,'Website','New','Pharmacy','UPI',2134.77,2134.77,2134.77,0.0,15,3,4,1,'Delivered',0,NULL),
('HYDORD0059','2026-02-28','Hyderabad','Telangana','Begumpet',500016,'App','Regular','Pharmacy','UPI',2152.32,2152.32,2152.32,0.0,5,2,NULL,NULL,'In Transit',0,NULL),
('HYDORD0060','2026-03-03','Hyderabad','Telangana','Begumpet',500016,'Marketplace','Premium','Appliances','Cash on Delivery',8969.16,8969.16,8969.16,0.0,18,5,NULL,NULL,'In Transit',0,NULL),
('HYDORD0061','2026-04-01','Hyderabad','Telangana','Dilsukhnagar',500060,'App','New','Groceries','Wallet',583.62,583.62,583.62,0.0,18,4,4,0,'Delivered',0,NULL),
('HYDORD0062','2026-03-15','Hyderabad','Telangana','Ameerpet',500038,'Marketplace','Regular','Books','UPI',1578.76,1578.76,1578.76,0.0,2,2,2,0,'Delivered',0,NULL),
('HYDORD0063','2026-01-10','Hyderabad','Telangana','Madhapur',500081,'App','New','Baby Care','Net Banking',4061.19,4061.19,4061.19,0.0,15,2,2,0,'Delivered',0,NULL),
('HYDORD0064','2026-02-18','Hyderabad','Telangana','Narsingi',500075,'Marketplace','Corporate','Home & Kitchen','Debit Card',7717.61,7717.61,7717.61,0.0,2,3,3,0,'Delivered',0,NULL),
('HYDORD0065','2026-02-03','Hyderabad','Telangana','HITEC City',500081,'App','New','Fashion','Cash on Delivery',4636.23,4636.23,0.0,4636.23,35,3,NULL,NULL,'Cancelled',1,'Address not serviceable'),
('HYDORD0066','2026-04-01','Hyderabad','Telangana','Ameerpet',500038,'App','Premium','Books','UPI',1466.0,1466.0,0.0,1466.0,8,3,NULL,NULL,'Cancelled',1,'Out of stock'),
('HYDORD0067','2026-03-24','Hyderabad','Telangana','Kukatpally',500072,'App','Corporate','Fashion','UPI',4993.75,4993.75,0.0,4993.75,20,3,NULL,NULL,'Cancelled',1,'Address not serviceable'),
('HYDORD0068','2026-03-31','Hyderabad','Telangana','Nallagandla',500019,'App','Corporate','Appliances','Cash on Delivery',23324.03,23324.03,0.0,23324.03,18,4,NULL,NULL,'Cancelled',1,'Out of stock'),
('HYDORD0069','2026-03-28','Hyderabad','Telangana','Gachibowli',500032,'Website','Corporate','Home & Kitchen','Cash on Delivery',6564.29,6564.29,0.0,6564.29,18,2,NULL,NULL,'Cancelled',1,'Price found lower elsewhere'),
('HYDORD0070','2026-03-23','Hyderabad','Telangana','LB Nagar',500074,'App','Corporate','Books','UPI',1572.37,1572.37,1572.37,0.0,12,4,6,2,'Delivered',0,NULL),
('HYDORD0071','2026-02-06','Hyderabad','Telangana','Nallagandla',500019,'App','Premium','Appliances','UPI',4605.3,4605.3,4605.3,0.0,20,2,1,0,'Delivered',0,NULL),
('HYDORD0072','2026-03-11','Hyderabad','Telangana','Narsingi',500075,'Website','Regular','Pharmacy','Cash on Delivery',1819.25,1819.25,1819.25,0.0,0,3,NULL,NULL,'In Transit',0,NULL),
('HYDORD0073','2026-01-17','Hyderabad','Telangana','Ameerpet',500038,'Marketplace','Regular','Books','UPI',582.88,582.88,582.88,0.0,5,4,5,1,'Delivered',0,NULL),
('HYDORD0074','2026-03-12','Hyderabad','Telangana','Financial District',500032,'App','New','Electronics','Cash on Delivery',21684.21,21684.21,21684.21,0.0,15,5,NULL,NULL,'In Transit',0,NULL),
('HYDORD0075','2026-03-03','Hyderabad','Telangana','LB Nagar',500074,'App','New','Appliances','UPI',19860.28,19860.28,19860.28,0.0,10,4,NULL,NULL,'In Transit',0,NULL),
('HYDORD0076','2026-04-12','Hyderabad','Telangana','Financial District',500032,'App','Regular','Appliances','UPI',22066.92,22066.92,22066.92,0.0,25,4,4,0,'Delivered',0,NULL),
('HYDORD0077','2026-03-03','Hyderabad','Telangana','Manikonda',500089,'Marketplace','Regular','Appliances','UPI',25534.75,25534.75,25534.75,0.0,12,6,8,2,'Returned',0,NULL),
('HYDORD0078','2026-01-06','Hyderabad','Telangana','Secunderabad',500003,'Website','Premium','Beauty & Personal Care','UPI',4909.85,4909.85,0.0,4909.85,35,5,NULL,NULL,'Cancelled',1,'High delivery ETA'),
('HYDORD0079','2026-01-13','Hyderabad','Telangana','Narsingi',500075,'App','New','Books','UPI',1751.93,1751.93,1751.93,0.0,2,6,9,3,'Delivered',0,NULL),
('HYDORD0080','2026-02-03','Hyderabad','Telangana','Secunderabad',500003,'Marketplace','Regular','Beauty & Personal Care','Cash on Delivery',4338.91,4338.91,4338.91,0.0,30,5,6,1,'Delivered',0,NULL),
('HYDORD0081','2026-04-08','Hyderabad','Telangana','LB Nagar',500074,'App','Premium','Groceries','Cash on Delivery',881.65,881.65,881.65,0.0,8,4,4,0,'Delivered',0,NULL),
('HYDORD0082','2026-01-13','Hyderabad','Telangana','Kondapur',500084,'App','Regular','Home & Kitchen','Debit Card',4015.06,4015.06,0.0,4015.06,12,5,NULL,NULL,'Cancelled',1,'No response at delivery confirmation'),
('HYDORD0083','2026-02-22','Hyderabad','Telangana','Miyapur',500049,'App','New','Electronics','Cash on Delivery',21655.52,21655.52,21655.52,0.0,10,4,4,0,'Delivered',0,NULL),
('HYDORD0084','2026-02-02','Hyderabad','Telangana','Narsingi',500075,'App','New','Groceries','Debit Card',1361.21,1361.21,1361.21,0.0,2,3,6,3,'Delivered',0,NULL),
('HYDORD0085','2026-03-17','Hyderabad','Telangana','Ameerpet',500038,'App','Regular','Beauty & Personal Care','Credit Card',4997.06,4997.06,4997.06,0.0,35,3,NULL,NULL,'In Transit',0,NULL),
('HYDORD0086','2026-03-15','Hyderabad','Telangana','Manikonda',500089,'Marketplace','Regular','Home & Kitchen','UPI',791.51,791.51,791.51,0.0,0,3,6,3,'Delivered',0,NULL),
('HYDORD0087','2026-02-06','Hyderabad','Telangana','Jubilee Hills',500033,'App','Regular','Mobile Accessories','UPI',3461.2,3461.2,3461.2,0.0,5,2,2,0,'Delivered',0,NULL),
('HYDORD0088','2026-03-24','Hyderabad','Telangana','Madhapur',500081,'App','Regular','Books','UPI',1655.4,1655.4,0.0,1655.4,12,2,NULL,NULL,'Cancelled',1,'Payment issue'),
('HYDORD0089','2026-04-11','Hyderabad','Telangana','Dilsukhnagar',500060,'Marketplace','Premium','Mobile Accessories','Cash on Delivery',1342.12,1342.12,1342.12,0.0,18,5,6,1,'Delivered',0,NULL),
('HYDORD0090','2026-02-13','Hyderabad','Telangana','Kondapur',500084,'Marketplace','Regular','Electronics','UPI',30830.78,30830.78,0.0,30830.78,20,6,NULL,NULL,'Cancelled',1,'Price found lower elsewhere'),
('HYDORD0091','2026-01-02','Hyderabad','Telangana','Begumpet',500016,'Website','Regular','Books','UPI',809.64,809.64,809.64,0.0,12,3,3,0,'Delivered',0,NULL),
('HYDORD0092','2026-03-02','Hyderabad','Telangana','Gachibowli',500032,'Website','Regular','Appliances','UPI',17176.77,17176.77,17176.77,0.0,25,4,5,1,'Delivered',0,NULL),
('HYDORD0093','2026-01-15','Hyderabad','Telangana','Kukatpally',500072,'App','New','Groceries','UPI',1991.43,1991.43,1991.43,0.0,5,2,4,2,'Delivered',0,NULL),
('HYDORD0094','2026-03-27','Hyderabad','Telangana','Dilsukhnagar',500060,'Website','Regular','Fashion','Debit Card',4193.91,4193.91,4193.91,0.0,20,5,4,0,'Delivered',0,NULL),
('HYDORD0095','2026-01-28','Hyderabad','Telangana','Narsingi',500075,'App','Regular','Pharmacy','Debit Card',2182.85,2182.85,2182.85,0.0,12,4,3,0,'Delivered',0,NULL),
('HYDORD0096','2026-01-25','Hyderabad','Telangana','Kondapur',500084,'App','Corporate','Books','UPI',1753.75,1753.75,1753.75,0.0,0,4,NULL,NULL,'In Transit',0,NULL),
('HYDORD0097','2026-01-17','Hyderabad','Telangana','Banjara Hills',500034,'App','New','Appliances','UPI',9751.14,9751.14,9751.14,0.0,10,6,NULL,NULL,'In Transit',0,NULL),
('HYDORD0098','2026-01-19','Hyderabad','Telangana','Kukatpally',500072,'Marketplace','Regular','Fashion','UPI',2649.45,2649.45,0.0,2649.45,15,2,NULL,NULL,'Cancelled',1,'Address not serviceable'),
('HYDORD0099','2026-01-07','Hyderabad','Telangana','Kukatpally',500072,'App','Premium','Appliances','UPI',10561.34,10561.34,10561.34,0.0,5,3,6,3,'Delivered',0,NULL),
('HYDORD0100','2026-03-20','Hyderabad','Telangana','Madhapur',500081,'Website','Premium','Appliances','UPI',25965.8,25965.8,25965.8,0.0,20,1,3,2,'Delivered',0,NULL),
('HYDORD0101','2026-03-04','Hyderabad','Telangana','Narsingi',500075,'App','New','Electronics','UPI',26784.86,26784.86,26784.86,0.0,18,2,4,2,'Delivered',0,NULL),
('HYDORD0102','2026-03-09','Hyderabad','Telangana','Ameerpet',500038,'Website','Regular','Baby Care','UPI',4703.84,4703.84,4703.84,0.0,20,2,2,0,'Delivered',0,NULL),
('HYDORD0103','2026-01-30','Hyderabad','Telangana','Financial District',500032,'Website','Regular','Books','UPI',700.04,700.04,700.04,0.0,10,3,4,1,'Delivered',0,NULL),
('HYDORD0104','2026-03-29','Hyderabad','Telangana','LB Nagar',500074,'App','New','Electronics','UPI',34376.66,34376.66,34376.66,0.0,0,4,5,1,'Delivered',0,NULL),
('HYDORD0105','2026-02-22','Hyderabad','Telangana','Manikonda',500089,'Website','Premium','Beauty & Personal Care','Debit Card',3121.93,3121.93,3121.93,0.0,25,7,7,0,'Delivered',0,NULL),
('HYDORD0106','2026-01-28','Hyderabad','Telangana','Kukatpally',500072,'App','Regular','Pharmacy','Debit Card',657.84,657.84,657.84,0.0,10,4,4,0,'Delivered',0,NULL),
('HYDORD0107','2026-04-19','Hyderabad','Telangana','Dilsukhnagar',500060,'Website','Corporate','Baby Care','Cash on Delivery',6528.41,6528.41,0.0,6528.41,10,1,NULL,NULL,'Cancelled',1,'Address not serviceable'),
('HYDORD0108','2026-02-13','Hyderabad','Telangana','Manikonda',500089,'App','New','Fashion','Cash on Delivery',4299.03,4299.03,4299.03,0.0,0,2,2,0,'Delivered',0,NULL),
('HYDORD0109','2026-01-28','Hyderabad','Telangana','Nallagandla',500019,'App','Regular','Mobile Accessories','UPI',4250.98,4250.98,4250.98,0.0,2,3,2,0,'Returned',0,NULL),
('HYDORD0110','2026-01-07','Hyderabad','Telangana','HITEC City',500081,'App','New','Beauty & Personal Care','Cash on Delivery',3848.23,3848.23,3848.23,0.0,5,3,NULL,NULL,'In Transit',0,NULL),
('HYDORD0111','2026-02-06','Hyderabad','Telangana','LB Nagar',500074,'App','Regular','Home & Kitchen','UPI',786.86,786.86,786.86,0.0,10,4,4,0,'Delivered',0,NULL),
('HYDORD0112','2026-04-08','Hyderabad','Telangana','Begumpet',500016,'Website','Regular','Electronics','UPI',16898.4,16898.4,0.0,16898.4,12,2,NULL,NULL,'Cancelled',1,'Customer changed mind'),
('HYDORD0113','2026-02-25','Hyderabad','Telangana','Gachibowli',500032,'App','Regular','Electronics','Debit Card',30234.71,30234.71,0.0,30234.71,20,4,NULL,NULL,'Cancelled',1,'Customer changed mind'),
('HYDORD0114','2026-02-11','Hyderabad','Telangana','Miyapur',500049,'Website','Premium','Baby Care','Cash on Delivery',3254.13,3254.13,3254.13,0.0,2,3,3,0,'Delivered',0,NULL),
('HYDORD0115','2026-02-21','Hyderabad','Telangana','Uppal',500039,'App','New','Home & Kitchen','Credit Card',1563.09,1563.09,1563.09,0.0,2,5,5,0,'Delivered',0,NULL),
('HYDORD0116','2026-02-14','Hyderabad','Telangana','Manikonda',500089,'App','Premium','Fashion','UPI',4114.39,4114.39,4114.39,0.0,5,2,2,0,'Delivered',0,NULL),
('HYDORD0117','2026-03-22','Hyderabad','Telangana','LB Nagar',500074,'App','Regular','Baby Care','Credit Card',4103.87,4103.87,0.0,4103.87,12,6,NULL,NULL,'Cancelled',1,'Duplicate order'),
('HYDORD0118','2026-03-02','Hyderabad','Telangana','Narsingi',500075,'App','Regular','Home & Kitchen','Cash on Delivery',5917.69,5917.69,5917.69,0.0,0,2,NULL,NULL,'In Transit',0,NULL),
('HYDORD0119','2026-02-06','Hyderabad','Telangana','HITEC City',500081,'App','Regular','Electronics','Cash on Delivery',23949.81,23949.81,23949.81,0.0,0,3,6,3,'Delivered',0,NULL),
('HYDORD0120','2026-03-15','Hyderabad','Telangana','Banjara Hills',500034,'Marketplace','Regular','Books','Cash on Delivery',1497.55,1497.55,1497.55,0.0,12,3,3,0,'Delivered',0,NULL),
('HYDORD0121','2026-01-23','Hyderabad','Telangana','Madhapur',500081,'App','New','Books','Wallet',782.24,782.24,782.24,0.0,10,4,NULL,NULL,'In Transit',0,NULL),
('HYDORD0122','2026-02-13','Hyderabad','Telangana','Madhapur',500081,'App','Premium','Mobile Accessories','UPI',1457.62,1457.62,0.0,1457.62,5,4,NULL,NULL,'Cancelled',1,'Payment issue'),
('HYDORD0123','2026-02-14','Hyderabad','Telangana','Ameerpet',500038,'Website','Corporate','Beauty & Personal Care','UPI',2926.93,2926.93,2926.93,0.0,25,2,2,0,'Delivered',0,NULL),
('HYDORD0124','2026-04-17','Hyderabad','Telangana','Uppal',500039,'App','New','Beauty & Personal Care','Cash on Delivery',4770.5,4770.5,0.0,4770.5,25,3,NULL,NULL,'Cancelled',1,'Payment issue'),
('HYDORD0125','2026-01-20','Hyderabad','Telangana','HITEC City',500081,'App','Regular','Electronics','Cash on Delivery',22824.53,22824.53,22824.53,0.0,18,4,4,0,'Delivered',0,NULL),
('HYDORD0126','2026-01-20','Hyderabad','Telangana','Miyapur',500049,'App','New','Baby Care','Credit Card',3082.21,3082.21,3082.21,0.0,8,3,6,3,'Delivered',0,NULL),
('HYDORD0127','2026-04-07','Hyderabad','Telangana','Narsingi',500075,'Website','New','Pharmacy','UPI',3214.65,3214.65,3214.65,0.0,12,3,6,3,'Delivered',0,NULL),
('HYDORD0128','2026-02-06','Hyderabad','Telangana','Nallagandla',500019,'Website','Regular','Beauty & Personal Care','Wallet',950.47,950.47,950.47,0.0,20,5,4,0,'Delivered',0,NULL),
('HYDORD0129','2026-02-17','Hyderabad','Telangana','Dilsukhnagar',500060,'App','Corporate','Appliances','Debit Card',8401.55,8401.55,0.0,8401.55,10,5,NULL,NULL,'Cancelled',1,'Out of stock'),
('HYDORD0130','2026-04-15','Hyderabad','Telangana','Narsingi',500075,'App','Corporate','Groceries','UPI',1064.41,1064.41,1064.41,0.0,2,3,NULL,NULL,'In Transit',0,NULL),
('HYDORD0131','2026-02-10','Hyderabad','Telangana','Kondapur',500084,'App','Premium','Mobile Accessories','Credit Card',3776.49,3776.49,3776.49,0.0,5,3,6,3,'Delivered',0,NULL),
('HYDORD0132','2026-01-01','Hyderabad','Telangana','HITEC City',500081,'App','New','Pharmacy','Debit Card',2123.59,2123.59,2123.59,0.0,2,4,NULL,NULL,'In Transit',0,NULL),
('HYDORD0133','2026-01-16','Hyderabad','Telangana','Madhapur',500081,'App','New','Baby Care','UPI',4318.31,4318.31,4318.31,0.0,0,6,6,0,'Delivered',0,NULL),
('HYDORD0134','2026-02-07','Hyderabad','Telangana','Financial District',500032,'App','New','Mobile Accessories','UPI',613.86,613.86,613.86,0.0,12,4,4,0,'Delivered',0,NULL),
('HYDORD0135','2026-03-11','Hyderabad','Telangana','Uppal',500039,'App','Premium','Appliances','Cash on Delivery',17183.23,17183.23,17183.23,0.0,18,3,4,1,'Delivered',0,NULL),
('HYDORD0136','2026-02-15','Hyderabad','Telangana','HITEC City',500081,'Website','Regular','Electronics','Credit Card',3295.6,3295.6,3295.6,0.0,18,3,3,0,'Delivered',0,NULL),
('HYDORD0137','2026-03-29','Hyderabad','Telangana','Narsingi',500075,'Website','Corporate','Books','Cash on Delivery',1441.9,1441.9,1441.9,0.0,18,2,NULL,NULL,'In Transit',0,NULL),
('HYDORD0138','2026-01-06','Hyderabad','Telangana','Banjara Hills',500034,'App','Corporate','Mobile Accessories','Net Banking',2557.88,2557.88,2557.88,0.0,10,7,6,0,'Delivered',0,NULL),
('HYDORD0139','2026-01-25','Hyderabad','Telangana','Ameerpet',500038,'App','Regular','Groceries','Debit Card',1030.84,1030.84,1030.84,0.0,15,2,5,3,'Delivered',0,NULL),
('HYDORD0140','2026-02-19','Hyderabad','Telangana','Secunderabad',500003,'App','Corporate','Books','Credit Card',626.75,626.75,0.0,626.75,2,5,NULL,NULL,'Cancelled',1,'Payment issue'),
('HYDORD0141','2026-03-11','Hyderabad','Telangana','Ameerpet',500038,'App','Regular','Electronics','UPI',30565.35,30565.35,30565.35,0.0,10,3,NULL,NULL,'In Transit',0,NULL),
('HYDORD0142','2026-01-06','Hyderabad','Telangana','Manikonda',500089,'Marketplace','Regular','Beauty & Personal Care','UPI',652.69,652.69,652.69,0.0,30,7,8,1,'Delivered',0,NULL),
('HYDORD0143','2026-04-06','Hyderabad','Telangana','Miyapur',500049,'Website','Corporate','Fashion','Debit Card',1257.38,1257.38,1257.38,0.0,15,3,4,1,'Delivered',0,NULL),
('HYDORD0144','2026-03-14','Hyderabad','Telangana','Madhapur',500081,'App','Regular','Books','Net Banking',1118.27,1118.27,1118.27,0.0,20,5,6,1,'Delivered',0,NULL),
('HYDORD0145','2026-03-25','Hyderabad','Telangana','Begumpet',500016,'App','New','Electronics','UPI',38498.47,38498.47,38498.47,0.0,5,3,4,1,'Delivered',0,NULL),
('HYDORD0146','2026-04-01','Hyderabad','Telangana','Narsingi',500075,'Marketplace','New','Baby Care','UPI',1165.54,1165.54,0.0,1165.54,2,3,NULL,NULL,'Cancelled',1,'Wrong item selected'),
('HYDORD0147','2026-01-12','Hyderabad','Telangana','Secunderabad',500003,'App','Regular','Electronics','Cash on Delivery',7878.96,7878.96,7878.96,0.0,10,3,4,1,'Delivered',0,NULL),
('HYDORD0148','2026-01-16','Hyderabad','Telangana','Banjara Hills',500034,'App','Premium','Pharmacy','Credit Card',1559.63,1559.63,1559.63,0.0,20,4,4,0,'Delivered',0,NULL),
('HYDORD0149','2026-01-12','Hyderabad','Telangana','HITEC City',500081,'Website','Regular','Books','Cash on Delivery',318.0,318.0,318.0,0.0,12,5,5,0,'Delivered',0,NULL),
('HYDORD0150','2026-03-29','Hyderabad','Telangana','Uppal',500039,'App','Regular','Appliances','Cash on Delivery',12269.36,12269.36,12269.36,0.0,0,7,7,0,'Delivered',0,NULL),
('HYDORD0151','2026-02-08','Hyderabad','Telangana','Miyapur',500049,'Marketplace','New','Pharmacy','UPI',3253.06,3253.06,3253.06,0.0,10,6,6,0,'Delivered',0,NULL),
('HYDORD0152','2026-03-12','Hyderabad','Telangana','Begumpet',500016,'App','New','Home & Kitchen','Cash on Delivery',7387.44,7387.44,7387.44,0.0,5,4,4,0,'Delivered',0,NULL),
('HYDORD0153','2026-04-03','Hyderabad','Telangana','Secunderabad',500003,'Marketplace','Premium','Baby Care','UPI',6657.84,6657.84,6657.84,0.0,10,2,2,0,'Delivered',0,NULL),
('HYDORD0154','2026-02-23','Hyderabad','Telangana','Gachibowli',500032,'Marketplace','Regular','Appliances','UPI',21273.45,21273.45,21273.45,0.0,20,3,4,1,'Delivered',0,NULL),
('HYDORD0155','2026-03-30','Hyderabad','Telangana','Madhapur',500081,'App','New','Beauty & Personal Care','Cash on Delivery',1769.14,1769.14,1769.14,0.0,25,4,5,1,'Delivered',0,NULL),
('HYDORD0156','2026-01-17','Hyderabad','Telangana','Manikonda',500089,'App','Regular','Electronics','UPI',11540.71,11540.71,11540.71,0.0,5,3,2,0,'Delivered',0,NULL),
('HYDORD0157','2026-02-19','Hyderabad','Telangana','Financial District',500032,'Marketplace','New','Fashion','Credit Card',1639.0,1639.0,1639.0,0.0,10,4,7,3,'Delivered',0,NULL),
('HYDORD0158','2026-03-01','Hyderabad','Telangana','LB Nagar',500074,'Marketplace','Premium','Books','UPI',1746.7,1746.7,0.0,1746.7,8,3,NULL,NULL,'Cancelled',1,'Address not serviceable'),
('HYDORD0159','2026-03-05','Hyderabad','Telangana','LB Nagar',500074,'App','Regular','Groceries','Debit Card',1695.89,1695.89,0.0,1695.89,15,6,NULL,NULL,'Cancelled',1,'Customer changed mind'),
('HYDORD0160','2026-03-14','Hyderabad','Telangana','Dilsukhnagar',500060,'App','New','Appliances','UPI',15106.54,15106.54,15106.54,0.0,5,3,3,0,'Delivered',0,NULL),
('HYDORD0161','2026-02-20','Hyderabad','Telangana','Manikonda',500089,'App','Premium','Mobile Accessories','Cash on Delivery',2810.47,2810.47,0.0,2810.47,15,2,NULL,NULL,'Cancelled',1,'Payment issue'),
('HYDORD0162','2026-04-02','Hyderabad','Telangana','Secunderabad',500003,'Website','Premium','Appliances','UPI',9736.77,9736.77,9736.77,0.0,18,3,3,0,'Delivered',0,NULL),
('HYDORD0163','2026-03-20','Hyderabad','Telangana','Ameerpet',500038,'App','Regular','Appliances','Debit Card',9054.93,9054.93,9054.93,0.0,0,4,5,1,'Delivered',0,NULL),
('HYDORD0164','2026-01-15','Hyderabad','Telangana','Financial District',500032,'App','Regular','Groceries','Cash on Delivery',2148.31,2148.31,2148.31,0.0,8,4,3,0,'Delivered',0,NULL),
('HYDORD0165','2026-01-22','Hyderabad','Telangana','Uppal',500039,'App','Regular','Baby Care','Credit Card',1960.61,1960.61,0.0,1960.61,2,5,NULL,NULL,'Cancelled',1,'High delivery ETA'),
('HYDORD0166','2026-02-23','Hyderabad','Telangana','Kukatpally',500072,'Website','Regular','Pharmacy','UPI',3348.5,3348.5,3348.5,0.0,0,6,6,0,'Delivered',0,NULL),
('HYDORD0167','2026-03-13','Hyderabad','Telangana','Secunderabad',500003,'App','Corporate','Books','Cash on Delivery',1659.4,1659.4,1659.4,0.0,12,2,3,1,'Delivered',0,NULL),
('HYDORD0168','2026-04-03','Hyderabad','Telangana','Begumpet',500016,'App','Regular','Pharmacy','Net Banking',3592.27,3592.27,3592.27,0.0,10,3,4,1,'Delivered',0,NULL),
('HYDORD0169','2026-03-30','Hyderabad','Telangana','LB Nagar',500074,'Marketplace','Regular','Mobile Accessories','Cash on Delivery',1473.1,1473.1,1473.1,0.0,20,4,6,2,'Delivered',0,NULL),
('HYDORD0170','2026-02-20','Hyderabad','Telangana','Manikonda',500089,'App','Corporate','Fashion','UPI',2578.18,2578.18,2578.18,0.0,35,4,5,1,'Delivered',0,NULL),
('HYDORD0171','2026-01-28','Hyderabad','Telangana','Banjara Hills',500034,'Website','Premium','Home & Kitchen','Net Banking',7657.15,7657.15,0.0,7657.15,8,2,NULL,NULL,'Cancelled',1,'No response at delivery confirmation'),
('HYDORD0172','2026-01-29','Hyderabad','Telangana','Jubilee Hills',500033,'App','New','Beauty & Personal Care','UPI',946.1,946.1,946.1,0.0,10,4,6,2,'Delivered',0,NULL),
('HYDORD0173','2026-03-02','Hyderabad','Telangana','LB Nagar',500074,'Website','Regular','Home & Kitchen','UPI',1710.91,1710.91,1710.91,0.0,8,6,5,0,'Delivered',0,NULL),
('HYDORD0174','2026-01-23','Hyderabad','Telangana','Financial District',500032,'App','Corporate','Fashion','Net Banking',5227.76,5227.76,5227.76,0.0,10,5,6,1,'Delivered',0,NULL),
('HYDORD0175','2026-01-02','Hyderabad','Telangana','Ameerpet',500038,'App','Regular','Electronics','Net Banking',27473.15,27473.15,27473.15,0.0,25,3,3,0,'Delivered',0,NULL),
('HYDORD0176','2026-03-01','Hyderabad','Telangana','Begumpet',500016,'Website','New','Electronics','UPI',30603.23,30603.23,30603.23,0.0,0,4,5,1,'Delivered',0,NULL),
('HYDORD0177','2026-03-14','Hyderabad','Telangana','Banjara Hills',500034,'App','New','Beauty & Personal Care','Debit Card',3445.5,3445.5,3445.5,0.0,10,2,2,0,'Delivered',0,NULL),
('HYDORD0178','2026-02-01','Hyderabad','Telangana','Gachibowli',500032,'App','New','Pharmacy','UPI',2317.74,2317.74,2317.74,0.0,0,3,4,1,'Delivered',0,NULL),
('HYDORD0179','2026-03-30','Hyderabad','Telangana','Jubilee Hills',500033,'App','New','Electronics','Cash on Delivery',38885.79,38885.79,38885.79,0.0,15,4,4,0,'Delivered',0,NULL),
('HYDORD0180','2026-02-07','Hyderabad','Telangana','Manikonda',500089,'App','Regular','Pharmacy','Net Banking',3760.37,3760.37,3760.37,0.0,12,3,5,2,'Delivered',0,NULL),
('HYDORD0181','2026-03-02','Hyderabad','Telangana','Dilsukhnagar',500060,'Website','Premium','Pharmacy','Credit Card',3045.17,3045.17,3045.17,0.0,20,4,7,3,'Delivered',0,NULL),
('HYDORD0182','2026-02-16','Hyderabad','Telangana','HITEC City',500081,'App','Corporate','Electronics','UPI',24694.42,24694.42,24694.42,0.0,10,3,3,0,'Delivered',0,NULL),
('HYDORD0183','2026-03-08','Hyderabad','Telangana','Narsingi',500075,'App','New','Pharmacy','Credit Card',1831.46,1831.46,0.0,1831.46,0,6,NULL,NULL,'Cancelled',1,'Price found lower elsewhere'),
('HYDORD0184','2026-02-28','Hyderabad','Telangana','Madhapur',500081,'App','Regular','Home & Kitchen','Credit Card',9127.59,9127.59,9127.59,0.0,2,5,4,0,'Delivered',0,NULL),
('HYDORD0185','2026-03-31','Hyderabad','Telangana','HITEC City',500081,'App','Regular','Groceries','Net Banking',408.71,408.71,408.71,0.0,15,6,6,0,'Delivered',0,NULL),
('HYDORD0186','2026-04-09','Hyderabad','Telangana','Financial District',500032,'Marketplace','Regular','Beauty & Personal Care','UPI',677.17,677.17,0.0,677.17,10,3,NULL,NULL,'Cancelled',1,'No response at delivery confirmation'),
('HYDORD0187','2026-02-20','Hyderabad','Telangana','Uppal',500039,'Website','New','Pharmacy','Debit Card',1893.66,1893.66,1893.66,0.0,20,7,9,2,'Delivered',0,NULL),
('HYDORD0188','2026-04-16','Hyderabad','Telangana','Jubilee Hills',500033,'App','New','Mobile Accessories','UPI',3503.33,3503.33,3503.33,0.0,0,6,8,2,'Delivered',0,NULL),
('HYDORD0189','2026-01-03','Hyderabad','Telangana','Jubilee Hills',500033,'App','New','Electronics','Cash on Delivery',36824.6,36824.6,36824.6,0.0,12,4,NULL,NULL,'In Transit',0,NULL),
('HYDORD0190','2026-01-30','Hyderabad','Telangana','Dilsukhnagar',500060,'Marketplace','New','Groceries','UPI',2045.33,2045.33,2045.33,0.0,12,2,NULL,NULL,'In Transit',0,NULL),
('HYDORD0191','2026-01-19','Hyderabad','Telangana','Uppal',500039,'App','New','Home & Kitchen','UPI',9007.9,9007.9,9007.9,0.0,5,4,6,2,'Delivered',0,NULL),
('HYDORD0192','2026-01-07','Hyderabad','Telangana','Manikonda',500089,'App','Corporate','Beauty & Personal Care','Credit Card',1001.32,1001.32,1001.32,0.0,30,3,3,0,'Delivered',0,NULL),
('HYDORD0193','2026-03-02','Hyderabad','Telangana','Jubilee Hills',500033,'App','Premium','Home & Kitchen','Debit Card',1351.15,1351.15,1351.15,0.0,15,3,5,2,'Delivered',0,NULL),
('HYDORD0194','2026-01-18','Hyderabad','Telangana','Nallagandla',500019,'App','New','Pharmacy','UPI',1567.33,1567.33,0.0,1567.33,20,3,NULL,NULL,'Cancelled',1,'Price found lower elsewhere'),
('HYDORD0195','2026-03-28','Hyderabad','Telangana','Madhapur',500081,'Website','Premium','Pharmacy','Credit Card',1020.41,1020.41,1020.41,0.0,8,4,5,1,'Delivered',0,NULL),
('HYDORD0196','2026-01-02','Hyderabad','Telangana','Banjara Hills',500034,'Website','Corporate','Electronics','Credit Card',29672.86,29672.86,29672.86,0.0,12,6,8,2,'Delivered',0,NULL),
('HYDORD0197','2026-03-12','Hyderabad','Telangana','Secunderabad',500003,'Website','Premium','Beauty & Personal Care','Cash on Delivery',1990.33,1990.33,0.0,1990.33,35,3,NULL,NULL,'Cancelled',1,'Wrong item selected'),
('HYDORD0198','2026-04-08','Hyderabad','Telangana','Secunderabad',500003,'App','Corporate','Mobile Accessories','UPI',3400.32,3400.32,3400.32,0.0,0,6,7,1,'Delivered',0,NULL),
('HYDORD0199','2026-03-16','Hyderabad','Telangana','Financial District',500032,'App','Regular','Pharmacy','UPI',2022.52,2022.52,2022.52,0.0,12,5,6,1,'Delivered',0,NULL),
('HYDORD0200','2026-03-04','Hyderabad','Telangana','LB Nagar',500074,'Website','Regular','Mobile Accessories','UPI',4146.82,4146.82,4146.82,0.0,20,3,2,0,'Delivered',0,NULL),
('HYDORD0201','2026-04-18','Hyderabad','Telangana','HITEC City',500081,'App','Corporate','Groceries','Credit Card',778.15,778.15,778.15,0.0,5,5,NULL,NULL,'In Transit',0,NULL),
('HYDORD0202','2026-02-28','Hyderabad','Telangana','Manikonda',500089,'Website','New','Baby Care','Net Banking',3889.21,3889.21,0.0,3889.21,15,1,NULL,NULL,'Cancelled',1,'Address not serviceable'),
('HYDORD0203','2026-03-10','Hyderabad','Telangana','Ameerpet',500038,'Marketplace','New','Beauty & Personal Care','Credit Card',752.68,752.68,752.68,0.0,10,2,2,0,'Returned',0,NULL),
('HYDORD0204','2026-04-15','Hyderabad','Telangana','Manikonda',500089,'Marketplace','New','Beauty & Personal Care','UPI',1443.08,1443.08,1443.08,0.0,15,3,4,1,'Delivered',0,NULL),
('HYDORD0205','2026-04-19','Hyderabad','Telangana','HITEC City',500081,'App','Regular','Groceries','UPI',453.81,453.81,453.81,0.0,0,4,4,0,'Returned',0,NULL),
('HYDORD0206','2026-03-24','Hyderabad','Telangana','Secunderabad',500003,'Marketplace','Regular','Electronics','Debit Card',38001.55,38001.55,0.0,38001.55,25,2,NULL,NULL,'Cancelled',1,'Duplicate order'),
('HYDORD0207','2026-03-29','Hyderabad','Telangana','Begumpet',500016,'App','Corporate','Baby Care','Cash on Delivery',454.13,454.13,454.13,0.0,8,5,5,0,'Delivered',0,NULL),
('HYDORD0208','2026-04-02','Hyderabad','Telangana','Nallagandla',500019,'App','Corporate','Home & Kitchen','UPI',5097.47,5097.47,5097.47,0.0,20,5,6,1,'Delivered',0,NULL),
('HYDORD0209','2026-04-05','Hyderabad','Telangana','Kukatpally',500072,'Marketplace','Premium','Electronics','Cash on Delivery',19202.07,19202.07,19202.07,0.0,5,1,2,1,'Delivered',0,NULL),
('HYDORD0210','2026-03-20','Hyderabad','Telangana','Nallagandla',500019,'App','Corporate','Mobile Accessories','UPI',2335.06,2335.06,2335.06,0.0,12,7,9,2,'Delivered',0,NULL),
('HYDORD0211','2026-03-29','Hyderabad','Telangana','Nallagandla',500019,'App','New','Baby Care','UPI',2132.01,2132.01,2132.01,0.0,15,2,2,0,'Delivered',0,NULL),
('HYDORD0212','2026-02-10','Hyderabad','Telangana','Manikonda',500089,'App','New','Groceries','Net Banking',539.13,539.13,539.13,0.0,2,5,5,0,'Delivered',0,NULL),
('HYDORD0213','2026-03-13','Hyderabad','Telangana','Dilsukhnagar',500060,'App','Regular','Electronics','UPI',25720.77,25720.77,0.0,25720.77,18,2,NULL,NULL,'Cancelled',1,'Price found lower elsewhere'),
('HYDORD0214','2026-02-19','Hyderabad','Telangana','HITEC City',500081,'Marketplace','Premium','Appliances','Debit Card',5903.91,5903.91,5903.91,0.0,20,4,4,0,'Returned',0,NULL),
('HYDORD0215','2026-03-05','Hyderabad','Telangana','Kukatpally',500072,'App','New','Beauty & Personal Care','UPI',1997.29,1997.29,1997.29,0.0,15,5,8,3,'Delivered',0,NULL),
('HYDORD0216','2026-01-26','Hyderabad','Telangana','Narsingi',500075,'App','New','Home & Kitchen','UPI',4992.76,4992.76,4992.76,0.0,12,5,NULL,NULL,'In Transit',0,NULL),
('HYDORD0217','2026-04-15','Hyderabad','Telangana','Kukatpally',500072,'App','Regular','Baby Care','Net Banking',6764.42,6764.42,6764.42,0.0,12,3,4,1,'Delivered',0,NULL),
('HYDORD0218','2026-03-23','Hyderabad','Telangana','LB Nagar',500074,'App','Corporate','Pharmacy','UPI',1545.81,1545.81,1545.81,0.0,8,5,5,0,'Delivered',0,NULL),
('HYDORD0219','2026-03-12','Hyderabad','Telangana','Gachibowli',500032,'App','Corporate','Books','Net Banking',1530.05,1530.05,1530.05,0.0,2,5,7,2,'Delivered',0,NULL),
('HYDORD0220','2026-01-18','Hyderabad','Telangana','Ameerpet',500038,'Website','New','Fashion','Credit Card',6444.2,6444.2,6444.2,0.0,35,2,4,2,'Delivered',0,NULL),
('HYDORD0221','2026-03-30','Hyderabad','Telangana','Financial District',500032,'Website','Regular','Mobile Accessories','Credit Card',4136.21,4136.21,4136.21,0.0,2,4,4,0,'Delivered',0,NULL),
('HYDORD0222','2026-02-15','Hyderabad','Telangana','Miyapur',500049,'Website','Regular','Groceries','Cash on Delivery',2138.6,2138.6,0.0,2138.6,12,4,NULL,NULL,'Cancelled',1,'Duplicate order'),
('HYDORD0223','2026-02-03','Hyderabad','Telangana','Jubilee Hills',500033,'Website','Regular','Appliances','Cash on Delivery',10853.69,10853.69,10853.69,0.0,25,2,NULL,NULL,'In Transit',0,NULL),
('HYDORD0224','2026-01-04','Hyderabad','Telangana','LB Nagar',500074,'App','New','Beauty & Personal Care','Net Banking',3731.71,3731.71,3731.71,0.0,25,5,NULL,NULL,'In Transit',0,NULL),
('HYDORD0225','2026-04-11','Hyderabad','Telangana','Banjara Hills',500034,'App','Regular','Mobile Accessories','Cash on Delivery',1605.37,1605.37,1605.37,0.0,10,4,3,0,'Delivered',0,NULL),
('HYDORD0226','2026-01-15','Hyderabad','Telangana','Gachibowli',500032,'App','Premium','Electronics','Credit Card',11378.47,11378.47,11378.47,0.0,10,7,7,0,'Delivered',0,NULL),
('HYDORD0227','2026-02-24','Hyderabad','Telangana','Narsingi',500075,'App','New','Beauty & Personal Care','Cash on Delivery',2159.24,2159.24,2159.24,0.0,15,4,7,3,'Delivered',0,NULL),
('HYDORD0228','2026-02-19','Hyderabad','Telangana','Gachibowli',500032,'Website','Premium','Pharmacy','UPI',2299.59,2299.59,2299.59,0.0,20,5,5,0,'Delivered',0,NULL),
('HYDORD0229','2026-01-26','Hyderabad','Telangana','Narsingi',500075,'Website','New','Books','Cash on Delivery',1178.09,1178.09,1178.09,0.0,2,4,5,1,'Returned',0,NULL),
('HYDORD0230','2026-01-23','Hyderabad','Telangana','Ameerpet',500038,'App','Corporate','Baby Care','UPI',2380.78,2380.78,2380.78,0.0,5,2,3,1,'Delivered',0,NULL),
('HYDORD0231','2026-03-07','Hyderabad','Telangana','Nallagandla',500019,'App','Regular','Fashion','Cash on Delivery',3724.28,3724.28,3724.28,0.0,10,3,3,0,'Delivered',0,NULL),
('HYDORD0232','2026-01-18','Hyderabad','Telangana','Miyapur',500049,'Marketplace','Regular','Books','Cash on Delivery',975.37,975.37,975.37,0.0,8,7,9,2,'Delivered',0,NULL),
('HYDORD0233','2026-03-06','Hyderabad','Telangana','LB Nagar',500074,'Marketplace','Regular','Books','UPI',332.27,332.27,332.27,0.0,0,3,3,0,'Delivered',0,NULL),
('HYDORD0234','2026-02-05','Hyderabad','Telangana','Jubilee Hills',500033,'App','Regular','Fashion','Credit Card',3471.88,3471.88,3471.88,0.0,5,5,NULL,NULL,'In Transit',0,NULL),
('HYDORD0235','2026-03-11','Hyderabad','Telangana','Manikonda',500089,'App','Regular','Groceries','Credit Card',1136.54,1136.54,1136.54,0.0,8,2,3,1,'Delivered',0,NULL),
('HYDORD0236','2026-01-05','Hyderabad','Telangana','Narsingi',500075,'Marketplace','New','Electronics','UPI',11096.32,11096.32,0.0,11096.32,18,5,NULL,NULL,'Cancelled',1,'Payment issue'),
('HYDORD0237','2026-04-11','Hyderabad','Telangana','Banjara Hills',500034,'App','Premium','Groceries','Cash on Delivery',661.5,661.5,661.5,0.0,10,4,5,1,'Delivered',0,NULL),
('HYDORD0238','2026-04-20','Hyderabad','Telangana','Uppal',500039,'Website','Corporate','Electronics','UPI',3901.08,3901.08,3901.08,0.0,15,3,3,0,'Delivered',0,NULL),
('HYDORD0239','2026-01-17','Hyderabad','Telangana','Jubilee Hills',500033,'Website','New','Mobile Accessories','Debit Card',2330.2,2330.2,2330.2,0.0,10,4,NULL,NULL,'In Transit',0,NULL),
('HYDORD0240','2026-01-10','Hyderabad','Telangana','HITEC City',500081,'Marketplace','Regular','Home & Kitchen','Credit Card',6214.9,6214.9,6214.9,0.0,0,3,3,0,'Delivered',0,NULL),
('HYDORD0241','2026-02-28','Hyderabad','Telangana','Manikonda',500089,'Marketplace','Premium','Appliances','UPI',13772.1,13772.1,13772.1,0.0,18,5,6,1,'Delivered',0,NULL),
('HYDORD0242','2026-03-15','Hyderabad','Telangana','Kukatpally',500072,'Marketplace','Regular','Books','Credit Card',273.51,273.51,273.51,0.0,18,5,4,0,'Returned',0,NULL),
('HYDORD0243','2026-02-26','Hyderabad','Telangana','Narsingi',500075,'Website','New','Beauty & Personal Care','UPI',3354.99,3354.99,0.0,3354.99,10,2,NULL,NULL,'Cancelled',1,'High delivery ETA'),
('HYDORD0244','2026-02-02','Hyderabad','Telangana','HITEC City',500081,'Website','Regular','Fashion','UPI',5031.39,5031.39,5031.39,0.0,30,4,4,0,'Delivered',0,NULL),
('HYDORD0245','2026-01-01','Hyderabad','Telangana','Banjara Hills',500034,'App','Regular','Fashion','Cash on Delivery',548.38,548.38,548.38,0.0,25,3,3,0,'Delivered',0,NULL),
('HYDORD0246','2026-02-24','Hyderabad','Telangana','Kukatpally',500072,'Website','Regular','Pharmacy','UPI',1362.4,1362.4,1362.4,0.0,10,2,2,0,'Delivered',0,NULL),
('HYDORD0247','2026-04-15','Hyderabad','Telangana','Kukatpally',500072,'App','Regular','Fashion','UPI',1484.7,1484.7,1484.7,0.0,25,4,4,0,'Delivered',0,NULL),
('HYDORD0248','2026-01-20','Hyderabad','Telangana','Financial District',500032,'App','Regular','Books','Debit Card',1403.91,1403.91,1403.91,0.0,15,2,3,1,'Delivered',0,NULL),
('HYDORD0249','2026-02-10','Hyderabad','Telangana','Kukatpally',500072,'Website','New','Electronics','UPI',13039.29,13039.29,13039.29,0.0,0,4,5,1,'Returned',0,NULL),
('HYDORD0250','2026-01-25','Hyderabad','Telangana','Nallagandla',500019,'Website','Regular','Groceries','Credit Card',1063.89,1063.89,1063.89,0.0,8,2,5,3,'Delivered',0,NULL),
('HYDORD0251','2026-01-10','Hyderabad','Telangana','Uppal',500039,'Marketplace','Corporate','Groceries','Wallet',1942.51,1942.51,1942.51,0.0,15,2,3,1,'Delivered',0,NULL),
('HYDORD0252','2026-01-23','Hyderabad','Telangana','LB Nagar',500074,'App','Corporate','Electronics','UPI',3112.99,3112.99,3112.99,0.0,0,3,5,2,'Delivered',0,NULL),
('HYDORD0253','2026-03-22','Hyderabad','Telangana','Uppal',500039,'App','Premium','Beauty & Personal Care','Credit Card',3195.42,3195.42,3195.42,0.0,20,3,3,0,'Delivered',0,NULL),
('HYDORD0254','2026-03-07','Hyderabad','Telangana','Banjara Hills',500034,'App','Corporate','Fashion','Cash on Delivery',5507.16,5507.16,5507.16,0.0,5,4,5,1,'Delivered',0,NULL),
('HYDORD0255','2026-04-04','Hyderabad','Telangana','Jubilee Hills',500033,'App','New','Electronics','Net Banking',3728.66,3728.66,0.0,3728.66,10,4,NULL,NULL,'Cancelled',1,'Payment issue'),
('HYDORD0256','2026-03-31','Hyderabad','Telangana','Gachibowli',500032,'Website','New','Mobile Accessories','Cash on Delivery',959.59,959.59,959.59,0.0,5,4,5,1,'Delivered',0,NULL),
('HYDORD0257','2026-01-16','Hyderabad','Telangana','Gachibowli',500032,'App','Regular','Beauty & Personal Care','UPI',3010.26,3010.26,3010.26,0.0,5,4,7,3,'Delivered',0,NULL),
('HYDORD0258','2026-02-16','Hyderabad','Telangana','Madhapur',500081,'App','Regular','Baby Care','UPI',6296.88,6296.88,6296.88,0.0,2,5,5,0,'Delivered',0,NULL),
('HYDORD0259','2026-01-01','Hyderabad','Telangana','Madhapur',500081,'App','Premium','Groceries','UPI',627.66,627.66,627.66,0.0,0,3,5,2,'Returned',0,NULL),
('HYDORD0260','2026-04-03','Hyderabad','Telangana','Secunderabad',500003,'App','New','Electronics','Cash on Delivery',3633.22,3633.22,3633.22,0.0,12,4,3,0,'Delivered',0,NULL),
('HYDORD0261','2026-01-09','Hyderabad','Telangana','Narsingi',500075,'App','Premium','Home & Kitchen','UPI',2967.58,2967.58,2967.58,0.0,10,1,1,0,'Delivered',0,NULL),
('HYDORD0262','2026-03-17','Hyderabad','Telangana','LB Nagar',500074,'App','Corporate','Pharmacy','Credit Card',784.51,784.51,784.51,0.0,15,5,NULL,NULL,'In Transit',0,NULL),
('HYDORD0263','2026-02-14','Hyderabad','Telangana','Gachibowli',500032,'App','Corporate','Groceries','Credit Card',918.89,918.89,918.89,0.0,8,4,4,0,'Delivered',0,NULL),
('HYDORD0264','2026-01-08','Hyderabad','Telangana','Kukatpally',500072,'App','Premium','Electronics','UPI',18228.8,18228.8,18228.8,0.0,18,5,8,3,'Delivered',0,NULL),
('HYDORD0265','2026-01-11','Hyderabad','Telangana','Kondapur',500084,'App','Regular','Beauty & Personal Care','UPI',4831.83,4831.83,4831.83,0.0,15,3,NULL,NULL,'In Transit',0,NULL),
('HYDORD0266','2026-02-10','Hyderabad','Telangana','Nallagandla',500019,'App','Premium','Mobile Accessories','UPI',1111.53,1111.53,0.0,1111.53,2,2,NULL,NULL,'Cancelled',1,'Wrong item selected'),
('HYDORD0267','2026-03-01','Hyderabad','Telangana','Secunderabad',500003,'Website','Regular','Appliances','UPI',13012.99,13012.99,13012.99,0.0,5,3,3,0,'Returned',0,NULL),
('HYDORD0268','2026-04-16','Hyderabad','Telangana','Madhapur',500081,'Website','New','Mobile Accessories','UPI',1934.04,1934.04,1934.04,0.0,0,7,NULL,NULL,'In Transit',0,NULL),
('HYDORD0269','2026-01-23','Hyderabad','Telangana','Gachibowli',500032,'App','Corporate','Books','Cash on Delivery',363.05,363.05,0.0,363.05,5,2,NULL,NULL,'Cancelled',1,'Out of stock'),
('HYDORD0270','2026-01-17','Hyderabad','Telangana','Banjara Hills',500034,'Marketplace','Premium','Mobile Accessories','Credit Card',2741.0,2741.0,2741.0,0.0,2,2,1,0,'Delivered',0,NULL),
('HYDORD0271','2026-01-26','Hyderabad','Telangana','Narsingi',500075,'Marketplace','Premium','Electronics','Debit Card',3229.2,3229.2,3229.2,0.0,25,3,2,0,'Returned',0,NULL),
('HYDORD0272','2026-04-16','Hyderabad','Telangana','Nallagandla',500019,'App','Regular','Beauty & Personal Care','Credit Card',1179.61,1179.61,1179.61,0.0,20,2,5,3,'Delivered',0,NULL),
('HYDORD0273','2026-01-05','Hyderabad','Telangana','Jubilee Hills',500033,'App','Regular','Books','UPI',647.64,647.64,0.0,647.64,5,2,NULL,NULL,'Cancelled',1,'No response at delivery confirmation'),
('HYDORD0274','2026-02-01','Hyderabad','Telangana','Dilsukhnagar',500060,'App','Premium','Beauty & Personal Care','Credit Card',2577.99,2577.99,2577.99,0.0,25,4,6,2,'Returned',0,NULL),
('HYDORD0275','2026-03-18','Hyderabad','Telangana','Jubilee Hills',500033,'Marketplace','New','Home & Kitchen','UPI',9365.32,9365.32,0.0,9365.32,8,3,NULL,NULL,'Cancelled',1,'Out of stock'),
('HYDORD0276','2026-02-04','Hyderabad','Telangana','Dilsukhnagar',500060,'Marketplace','Premium','Groceries','Credit Card',2167.93,2167.93,2167.93,0.0,15,4,5,1,'Delivered',0,NULL),
('HYDORD0277','2026-04-19','Hyderabad','Telangana','Miyapur',500049,'Website','New','Baby Care','UPI',4283.89,4283.89,4283.89,0.0,12,3,3,0,'Delivered',0,NULL),
('HYDORD0278','2026-01-25','Hyderabad','Telangana','LB Nagar',500074,'App','Regular','Fashion','Cash on Delivery',1812.85,1812.85,1812.85,0.0,35,2,NULL,NULL,'In Transit',0,NULL),
('HYDORD0279','2026-03-20','Hyderabad','Telangana','Banjara Hills',500034,'Marketplace','Premium','Mobile Accessories','Credit Card',1625.25,1625.25,1625.25,0.0,0,5,5,0,'Delivered',0,NULL),
('HYDORD0280','2026-01-19','Hyderabad','Telangana','Kondapur',500084,'App','Premium','Mobile Accessories','Wallet',1931.28,1931.28,1931.28,0.0,2,7,NULL,NULL,'In Transit',0,NULL),
('HYDORD0281','2026-01-18','Hyderabad','Telangana','Miyapur',500049,'Marketplace','Premium','Beauty & Personal Care','Credit Card',1118.75,1118.75,1118.75,0.0,25,4,4,0,'Delivered',0,NULL),
('HYDORD0282','2026-04-15','Hyderabad','Telangana','Miyapur',500049,'Website','Regular','Home & Kitchen','UPI',11420.29,11420.29,11420.29,0.0,15,7,NULL,NULL,'In Transit',0,NULL),
('HYDORD0283','2026-02-10','Hyderabad','Telangana','Jubilee Hills',500033,'App','Regular','Electronics','Net Banking',11138.83,11138.83,11138.83,0.0,18,5,5,0,'Delivered',0,NULL),
('HYDORD0284','2026-01-12','Hyderabad','Telangana','Secunderabad',500003,'Website','Regular','Home & Kitchen','UPI',9593.33,9593.33,9593.33,0.0,0,3,2,0,'Delivered',0,NULL),
('HYDORD0285','2026-04-04','Hyderabad','Telangana','Financial District',500032,'App','Corporate','Beauty & Personal Care','Cash on Delivery',776.71,776.71,0.0,776.71,35,4,NULL,NULL,'Cancelled',1,'Duplicate order'),
('HYDORD0286','2026-04-13','Hyderabad','Telangana','Madhapur',500081,'App','Regular','Mobile Accessories','UPI',4023.71,4023.71,4023.71,0.0,5,3,3,0,'Delivered',0,NULL),
('HYDORD0287','2026-01-12','Hyderabad','Telangana','Secunderabad',500003,'Website','Regular','Baby Care','Debit Card',4696.67,4696.67,0.0,4696.67,15,3,NULL,NULL,'Cancelled',1,'High delivery ETA'),
('HYDORD0288','2026-01-27','Hyderabad','Telangana','Banjara Hills',500034,'Website','Regular','Appliances','Credit Card',8612.86,8612.86,0.0,8612.86,12,3,NULL,NULL,'Cancelled',1,'No response at delivery confirmation'),
('HYDORD0289','2026-04-18','Hyderabad','Telangana','LB Nagar',500074,'App','New','Mobile Accessories','UPI',2906.64,2906.64,0.0,2906.64,18,5,NULL,NULL,'Cancelled',1,'Out of stock'),
('HYDORD0290','2026-01-22','Hyderabad','Telangana','Ameerpet',500038,'App','Corporate','Books','Debit Card',982.55,982.55,982.55,0.0,10,3,3,0,'Delivered',0,NULL),
('HYDORD0291','2026-02-19','Hyderabad','Telangana','Miyapur',500049,'App','Regular','Beauty & Personal Care','UPI',2485.77,2485.77,2485.77,0.0,15,3,4,1,'Delivered',0,NULL),
('HYDORD0292','2026-01-20','Hyderabad','Telangana','Kondapur',500084,'App','New','Mobile Accessories','Credit Card',1216.93,1216.93,1216.93,0.0,0,5,7,2,'Delivered',0,NULL),
('HYDORD0293','2026-02-23','Hyderabad','Telangana','Dilsukhnagar',500060,'App','Regular','Books','Cash on Delivery',831.69,831.69,0.0,831.69,0,3,NULL,NULL,'Cancelled',1,'Wrong item selected'),
('HYDORD0294','2026-01-23','Hyderabad','Telangana','Miyapur',500049,'App','Corporate','Pharmacy','UPI',1795.65,1795.65,1795.65,0.0,5,7,8,1,'Delivered',0,NULL),
('HYDORD0295','2026-04-04','Hyderabad','Telangana','HITEC City',500081,'App','New','Appliances','UPI',12887.4,12887.4,0.0,12887.4,0,3,NULL,NULL,'Cancelled',1,'Payment issue'),
('HYDORD0296','2026-01-19','Hyderabad','Telangana','Kondapur',500084,'Website','Corporate','Baby Care','Credit Card',6202.9,6202.9,6202.9,0.0,15,6,7,1,'Delivered',0,NULL),
('HYDORD0297','2026-03-04','Hyderabad','Telangana','LB Nagar',500074,'Website','New','Home & Kitchen','UPI',5239.43,5239.43,5239.43,0.0,15,4,5,1,'Delivered',0,NULL),
('HYDORD0298','2026-01-07','Hyderabad','Telangana','LB Nagar',500074,'Website','Corporate','Mobile Accessories','UPI',1441.47,1441.47,1441.47,0.0,18,3,3,0,'Delivered',0,NULL),
('HYDORD0299','2026-01-30','Hyderabad','Telangana','Kukatpally',500072,'App','Regular','Books','Credit Card',1167.97,1167.97,1167.97,0.0,2,4,4,0,'Delivered',0,NULL),
('HYDORD0300','2026-04-16','Hyderabad','Telangana','Financial District',500032,'Marketplace','Premium','Appliances','Debit Card',5647.13,5647.13,0.0,5647.13,15,3,NULL,NULL,'Cancelled',1,'No response at delivery confirmation')
"""

# ---------- CREATE DB ----------
conn = sqlite3.connect(":memory:")
conn.executescript(sql_script)

df = pd.read_sql_query("SELECT * FROM orders_new", conn)

# ---------- PREPROCESS ----------
df["order_date"] = pd.to_datetime(df["order_date"])
df["cancelled_flag"] = df["cancelled_flag"].astype(int)

ml_df = df.drop(columns=["order_id", "cancellation_reason", "city", "state"])

ml_df["actual_delivery_days"] = ml_df["actual_delivery_days"].fillna(-1)
ml_df["delivery_delay_days"] = ml_df["delivery_delay_days"].fillna(-1)

ml_df["order_month"] = ml_df["order_date"].dt.month
ml_df["order_day"] = ml_df["order_date"].dt.day
ml_df = ml_df.drop(columns=["order_date"])

# ---------- FEATURE ENGINEERING ----------
df["order_date"]          = pd.to_datetime(df["order_date"])
df["cancelled_flag"]      = df["cancelled_flag"].astype(int)
df["actual_delivery_days"]= df["actual_delivery_days"].fillna(-1)
df["delivery_delay_days"] = df["delivery_delay_days"].fillna(-1)
df["order_month"]         = df["order_date"].dt.month
df["order_day"]           = df["order_date"].dt.day

# Features used: pre-order info + delivery outcome (no revenue-derived leakage)
FEATURES = [
    "pincode", "order_amount", "discount_percent", "promised_delivery_days",
    "actual_delivery_days", "delivery_delay_days", "order_month", "order_day",
    "locality", "sales_channel", "customer_segment", "product_category", "payment_method",
]

X = df[FEATURES].copy()
y = df["cancelled_flag"]

# ---------- ENCODING ----------
X = pd.get_dummies(X, drop_first=True)

# ---------- TRAIN / TEST SPLIT ----------
from sklearn.model_selection import train_test_split

X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, random_state=42, stratify=y
)

# ---------- MODEL (Random Forest — balanced class weight) ----------
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import classification_report, accuracy_score, roc_auc_score

model = RandomForestClassifier(
    n_estimators=100,
    max_depth=5,
    class_weight="balanced",   # handles 247:53 class imbalance
    random_state=42,
)
model.fit(X_train, y_train)

# ---------- EVALUATION ----------
y_pred = model.predict(X_test)
y_prob = model.predict_proba(X_test)[:, 1]

print(f"Accuracy : {accuracy_score(y_test, y_pred):.3f}")
print(f"ROC-AUC  : {roc_auc_score(y_test, y_prob):.3f}")
print()
print(classification_report(y_test, y_pred, target_names=["Not Cancelled", "Cancelled"]))

# ---------- SAVE ----------
pickle.dump(model,    open("model.pkl",   "wb"))
pickle.dump(X.columns, open("columns.pkl", "wb"))

print("✅ model.pkl and columns.pkl saved successfully")
