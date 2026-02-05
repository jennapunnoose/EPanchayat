from django.urls import path

from e_panchayath_app.staff_views import Indexview, Addproduct, View_Product, Reject, View_confirm_order,AppliedServicesview,ApproveView,RejectView

urlpatterns = [

    path('',Indexview.as_view()),
    path('addproduct',Addproduct.as_view()),
    path('viewproduct',View_Product.as_view()),
    path('remove',Reject.as_view()),
    path('View_confirm_order',View_confirm_order.as_view()),

    path('appliedserviceview',AppliedServicesview.as_view()),
    path('Approve',ApproveView.as_view()),
    path('Reject',RejectView.as_view()),
]


def urls():
    return urlpatterns, 'staff','staff'