from django.shortcuts import render
from django.http import JsonResponse
from django.views.decorators.csrf import csrf_exempt
from django.views.decorators.http import require_http_methods
import json
from .models import Category,Product,Cart,OrderDetails1,Complaint,CustomerTable,Review,Shop,Login
from django.utils import timezone

@csrf_exempt
@require_http_methods(["POST"])
def categoryInsert(request):
    data=json.loads(request.body)
    category=Category.objects.create(
        name=data['name'],
        description=data['description']

    )
    return JsonResponse({"message" : "category added","id" : category.id})

@csrf_exempt
def categoryGet(request):
    data = Category.objects.all()   # Get all products from the database
    data_list = [
        {
            "id": item.id,
            "name": item.name,
            "description": item.description
        }
        for item in data
    ]
    return JsonResponse(data_list, safe=False)  # Send back the list as JSON    


# @csrf_exempt
# def categoryDel(request,id):
#     data=Category.objects.get(id=id)
#     data.delete()
#     return JsonResponse({"message": "item deleted"})

@csrf_exempt
def categoryDel(request, id):
    if request.method == "DELETE":
        try:
            category = Category.objects.get(id=id)
            category.delete()
            return JsonResponse({"message": "item deleted"})
        except ObjectDoesNotExist:
            return JsonResponse({"error": "Category not found"}, status=404)
    else:
        return JsonResponse({"error": "Invalid request method"}, status=405)

   

@csrf_exempt
@require_http_methods(["POST"])
def categoryEdit(request,id):
    data=json.loads(request.body)
    category=Category.objects.get(id=id)
    category.name=data.get('name',category.name)
    category.description=data.get('description',category.description)
    category.save()
    return JsonResponse({"message":"category updated"})




@csrf_exempt
def categoryUpdateView(request,id):
    upda=Category.objects.get(id=id)
    data={"id" : upda.id, "name":upda.name, "description":upda.description},
    return JsonResponse(data,safe=False) 

    # product model

@csrf_exempt
@require_http_methods(["POST"])
def productInsert(request):

    data=json.loads(request.body)
    category_obj = Category.objects.get(id=data['category'])
    product=Product.objects.create(
        name=data['name'],
        price=data['price'],
        stock=data['stock'],
        category=category_obj,
    )   
    return JsonResponse({"message": "product added","id" : product.id}) 

    
@csrf_exempt
def productGet(request):
    data=Product.objects.all()
    data_list=[
        {
            "id":item.id,
            "name": item.name,
            "price":item.price,
            "stock":item.stock
        }
        for item in data
    ]
    return JsonResponse(data_list,safe=False)


    
@csrf_exempt
def productDel(request,id):
    data=Product.objects.get(id=id)
    data.delete()
    return JsonResponse({"message": "item deleted"})


@csrf_exempt
def productUpdateView(request,id):
    upda=Product.objects.get(id=id)
    data={"id" : upda.id, "name":upda.name,"price" :upda.price, "stock":upda.stock}
    return JsonResponse(data,safe=False) 



@csrf_exempt
@require_http_methods(["POST"])
def productEdit(request, id):
    data = json.loads(request.body)
    product = Product.objects.get(id=id)

    product.name = data.get('name', product.name)
    product.stock = data.get('stock', product.stock)   # fixed
    product.price = data.get('price', product.price)   # fixed
   

    product.save()
    return JsonResponse({"message": "product updated"})    

@csrf_exempt
def customerGet(request):
    data=Product.objects.all()
    data_list=[
        {
            "id": item.id,
            "name":item.name,
            "price":item.price,
            "stock":item.stock,
            "category":item.category.name
        }
        for item in data
    ]
    return JsonResponse(data_list,safe=False)


@csrf_exempt
def add_to_cart(request):
    data=json.loads(request.body)

    product_id= data.get('productId')
    product= Product.objects.get(id=product_id)
    cart_item=Cart.objects.filter(
        product=product,
    ).first()
    if cart_item:
        cart_item.quantity+=1
        cart_item.save()
    else:
        Cart.objects.create(
            product=product,
            quantity=1
        )  
        return JsonResponse({"message": "Added to cart"}) 

@csrf_exempt
def cartGet(request):
    data=Cart.objects.all()
    data_list=[
        {
            "id":item.id,
            "quantity":item.quantity,
            "name":item.product.name,
            "price":item.product.price
        }
        for item in data
    ]         
    return JsonResponse({"carts": data_list})  


    
@csrf_exempt
def orderInsert(request):
    carts = Cart.objects.all()

    for item in carts:
        OrderDetails1.objects.create(
            product_id=item.product,
            quantity=item.quantity,
            order_date=timezone.now().date(),  # or DateField better
            status="pending"
        )

    carts.delete()  # clear cart after order

    return JsonResponse({"message": "Order placed successfully"})



@csrf_exempt
def orderGet(request):
    data = OrderDetails1.objects.all()   # Get all products from the database
    data_list = [
        {
            "product_id" :item.product_id.name,
            "quantity" :item.quantity,
            "order_date":item.order_date,
            "status":item.status,
            "orderid":item.orderId
        }
        for item in data
    ]
    return JsonResponse(data_list, safe=False) 

@csrf_exempt
def orderUpdateView(request,id):
   order=OrderDetails1.objects.get(orderId=id)
   order.status="accepted"
   order.save()
   return JsonResponse({"message": "order accepted"})
@csrf_exempt
def orderReject(request,id):
    orderRej=OrderDetails1.objects.get(orderId=id)
    orderRej.status="rejected"
    orderRej.save()
    return JsonResponse({"message": "order rejected"})


@csrf_exempt
def addComplaint(request):
    if request.method == "POST":
        data = json.loads(request.body)

        order_id = data.get("order_id")
        print(order_id)
     
        complaint = data.get("complaint")
        print(complaint)

        Complaint.objects.create(
            orderId_id=order_id,   # use order_id if it's a ForeignKey
            complaints=complaint,
            complaint_date=timezone.now() 
        )

        return JsonResponse({"message": "Complaint submitted"})

# from django.utils import timezone

# @csrf_exempt
# def addComplaint(request):
#     if request.method == "POST":
#         data = json.loads(request.body)

#         order_id = data.get("order_id")
#         complaint = data.get("complaint")

#         Complaint.objects.create(
#             orderId_id=order_id,   # ✅ FIXED
#             complaint=complaint,
#             complaint_date=timezone.now()
#         )

#         return JsonResponse({"message": "Complaint submitted"})


@csrf_exempt
def complaintGet(request):
    data = Complaint.objects.all()
    data_list = [
        {
            "complaint_id": item.complaintId,
            
            "product_name": item.orderId.product_id.name,  # via related order
            "complaint_date": item.complaint_date,
            "complaints": item.complaints  # this is a DateField
        }
        for item in data
    ]
    return JsonResponse(data_list, safe=False,)      

@csrf_exempt
@require_http_methods(["POST"])
def CustomerInsert(request):
    try:
        data = json.loads(request.body)

        customer = CustomerTable.objects.create(
            name=data['name'],
            phoneNo=data['phoneNo'],
            email=data['email'],
            address=data['address']
        )

        login = Login.objects.create(
            username=data['email'],
            password=data['phoneNo'],
            Category="customer"
        )

        return JsonResponse({"message": "customer added"})

    except Exception as e:
        return JsonResponse({"error": str(e)}, status=500)



@csrf_exempt
def CustomerGet(request):
    data = CustomerTable.objects.all()   # Get all products from the database
    data_list = [
        {
            "id": item.customerId,   
           "name": item.name,
           "phoneNo": item.phoneNo,
           "email":item.email,
           "address":item.address
        }
        for item in data
    ]
    return JsonResponse(data_list, safe=False)    


@csrf_exempt
def reviewInsert(request):
    if request.method == "POST":
        data = json.loads(request.body)

        product_id = data.get("product_id")
        print(product_id)
     
        review = data.get("review")
        print(review)

        Review.objects.create(
           productId_id=product_id,
           review=review,
           review_date=timezone.now() 
        )

        return JsonResponse({"message": "Review submitted"})
@csrf_exempt
def reviewGet(request):

    product_id = request.GET.get("product_id")

    if product_id:
        data = Review.objects.filter(productId_id=product_id)
    else:
        data = Review.objects.all()

    data_list = [
        {
            "review_id": item.reviewId,
            "product_name": item.productId.name,
            "review_date": item.review_date,
            "review": item.review
        }
        for item in data
    ]

    return JsonResponse(data_list, safe=False)

@csrf_exempt
@require_http_methods(["POST"])
def shopInsert(request):
    data=json.loads(request.body)
    shop=Shop.objects.create(
        shopName=data['name'],
        Address=data['address'],
        pincode=data['pincode'],
        phone=data['phone'],
        email=data['email']

    )
    login=Login.objects.create(
        username=data['email'],
        password=data['phone'],
        Category="shop"
    )
    return JsonResponse({"message":"added"})

@csrf_exempt
def shopView(request):
    data=Shop.objects.all()
    data_list=[
      {  
        "shopId":item.shopId,
        "name":item.shopName,
        "address":item.Address,
        "phone":item.phone,
        "pincode":item.pincode,
        "email":item.email,
      }
      for item in data  
    ]
    return JsonResponse(data_list,safe=False)

@csrf_exempt
def login_user(request):
    if request.method == "POST":
        try:
            data = json.loads(request.body)
            u= data.get('username')
            p = data.get('password')

            # Validate credentials
            try:
                user = Login.objects.get(username=u, password=p)
                return JsonResponse({
                    "message": "Login successful",
                    "username": user.username,
                    "category": user.Category
                })
            except Login.DoesNotExist:
                return JsonResponse({"error": "Invalid credentials"}, status=401)

        except Exception as e:
            return JsonResponse({"error": str(e)}, status=500)
    else:
        return JsonResponse({"error": "POST method required"}, status=405)















         
















































       