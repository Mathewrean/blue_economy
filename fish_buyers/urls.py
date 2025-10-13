from django.urls import path
from . import views

app_name = 'fish_buyers'

urlpatterns = [
    path('marketplace/', views.marketplace, name='marketplace'),
    path('catch/<int:catch_id>/', views.catch_detail, name='catch_detail'),
    path('catch/<int:catch_id>/purchase/', views.purchase_catch, name='purchase_catch'),
    path('catch/<int:catch_id>/bid/', views.bid_on_catch, name='bid_on_catch'),
    path('purchases/', views.my_purchases, name='my_purchases'),
    path('purchase/<int:purchase_id>/', views.purchase_detail, name='purchase_detail'),
    path('bids/', views.my_bids, name='my_bids'),
    path('requests/', views.fish_requests, name='fish_requests'),
    path('requests/create/', views.create_fish_request, name='create_fish_request'),
    path('my-requests/', views.my_fish_requests, name='my_fish_requests'),
    path('dashboard/', views.buyer_dashboard, name='dashboard'),
]
