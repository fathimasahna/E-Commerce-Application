from django.db import models

# Create your models here.
class Category(models.Model):
    id=models.AutoField(primary_key=True)
    name=models.CharField(max_length=100)
    description=models.CharField(max_length=100)

    

class Product(models.Model): 
    name=models.CharField(max_length=100)
    price=models.FloatField()
    stock=models.IntegerField()
    category = models.ForeignKey(Category, on_delete=models.CASCADE)   


class Cart(models.Model):
    product=models.ForeignKey('Product',on_delete=models.CASCADE)  
    quantity=models.IntegerField(default=1) 

class OrderDetails(models.Model):
    orderId=models.AutoField(primary_key=True)
    product_id=models.ForeignKey(Product,on_delete=models.CASCADE)
    quantity=models.IntegerField(default=1)
    order_date=models.CharField(max_length=100)
    status=models.CharField(max_length=100)

class OrderDetails1(models.Model):
    orderId=models.AutoField(primary_key=True)
    product_id=models.ForeignKey(Product,on_delete=models.CASCADE)
    quantity=models.IntegerField(default=1)
    order_date=models.CharField(max_length=100)
    status=models.CharField(max_length=100)

class Complaint(models.Model):
    complaintId=models.AutoField(primary_key=True)
    orderId=models.ForeignKey(OrderDetails1,on_delete=models.CASCADE)
    complaint_date=models.CharField(max_length=100)
    complaints=models.CharField(max_length=100)

class CustomerTable(models.Model):
    customerId=models.AutoField(primary_key=True)
    name=models.CharField(max_length=100)
    phoneNo=models.CharField(max_length=100)  
    email=models.CharField(max_length=100)  
    address=models.CharField(max_length=100)  

class Review(models.Model):
    reviewId=models.AutoField(primary_key=True)
    productId=models.ForeignKey('Product',on_delete=models.CASCADE)
    review_date=models.DateField(auto_now_add=True)
    review=models.CharField(max_length=100)

class Shop(models.Model):
    shopId=models.AutoField(primary_key=True)
    shopName=models.CharField(max_length=100)
    Address=models.CharField(max_length=100)
    pincode=models.CharField(max_length=100)
    phone=models.CharField(max_length=100)
    email=models.CharField(max_length=100)


class Login(models.Model):
    username=models.CharField(max_length=100,primary_key=True)
    password=models.CharField(max_length=100)
    Category=models.CharField(max_length=100)


    

