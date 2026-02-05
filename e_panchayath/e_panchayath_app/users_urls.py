from django.urls import path

from e_panchayath_app.users_views import Indexview, Serviceview, RequestView, UpdateProfile, ApplyApplication, \
    AppliedServicesStatusView, View_Productgallery, CartView, View_Cart, Payment, chpayment, View_confirm_order, \
    cancel_order,UpdateCartView

urlpatterns = [

    path('',Indexview.as_view()),
    path('path',Indexview.as_view()),
    path('applyservice',Serviceview.as_view()),
    path('apply',RequestView.as_view()),
    path('updateprofile',UpdateProfile.as_view()),
    path('applyapplication',ApplyApplication.as_view()),
    path('status',AppliedServicesStatusView.as_view()),
    path('gallery',View_Productgallery.as_view()),
    path('update_cart',UpdateCartView.as_view()),
    path('CartView',CartView.as_view()),
    path('view_cart',View_Cart.as_view()),
    path('Payment',Payment.as_view()),
    path('chpayment', chpayment.as_view()),
    path('View_confirm_order',View_confirm_order.as_view()),
    path('cancel_order', cancel_order.as_view()),

]


def urls():
    return urlpatterns, 'users','users'