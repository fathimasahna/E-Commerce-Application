
from django.urls import path
from . import views
urlpatterns = [
   path('categoryInsert/',views.categoryInsert,name='categoryInsert'),
   path('categoryGet/',views.categoryGet,name='categoryGet'),
   path('categoryDel/<int:id>/',views.categoryDel,name='categoryDel'),
   path('categoryUpdateView/<int:id>/',views.categoryUpdateView,name='categoryUpdateView'),
   path('categoryEdit/<int:id>/',views.categoryEdit,name='categoryEdit'),
   path('productInsert/',views.productInsert,name='productInsert'),
   path('productGet/',views.productGet,name='productGet'),
   path('productDel/<int:id>/',views.productDel,name='productDel'),
   path('productUpdateView/<int:id>/',views.productUpdateView,name='productUpdateView'),
   path('productEdit/<int:id>/',views.productEdit,name='productEdit'),

   path('customerGet',views.customerGet,name='customerGet'),
   path('add_to_cart',views.add_to_cart,name='add_to_cart'),
   path('cartGet',views.cartGet,name='cartGet'),
   
   path('orderInsert',views.orderInsert,name='orderInsert'),
   path('orderGet',views.orderGet,name='orderGet'),
   path('orderUpdateView/<int:id>/',views.orderUpdateView,name='orderUpdateView'),
   path('orderReject/<int:id>/',views.orderReject,name='orderReject'),
   path('addComplaint/',views.addComplaint,name='addComplaint'),
   path('complaintGet/',views.complaintGet,name='complaintGet'),
   path('CustomerInsert/',views.CustomerInsert,name='CustomerInsert'),
   path('CustomerGet/',views.CustomerGet,name='CustomerGet'),
   path('reviewInsert/',views.reviewInsert,name='reviewInsert'),
  path('reviewGet/', views.reviewGet, name='reviewGet'),
   path('shopInsert/',views.shopInsert,name='shopInsert'),
   path('shopView/',views.shopView,name='shopView'),
   path('login/', views.login_user, name='login_user')

  
]
 
