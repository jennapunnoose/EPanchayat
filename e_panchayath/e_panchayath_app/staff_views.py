from django.shortcuts import redirect, render
from django.core.files.storage import FileSystemStorage
from django.views import View
from django.views.generic import TemplateView
from e_panchayath_app.models import Citizen, Product, Cart,Application
from django.contrib.auth.mixins import LoginRequiredMixin

class Indexview(LoginRequiredMixin,TemplateView):
    template_name = 'staff/index.html'
    
class Addproduct(LoginRequiredMixin,TemplateView):
    template_name = 'staff/addproduct.html'
    
    def post(self, request,*args,**kwargs):
        # user = User.objects.get(pk=self.request.user.id)
        product_name = request.POST['product_name']

        price = request.POST['price']
        desc = request.POST['desc']
        image = request.FILES['image']
        fii = FileSystemStorage()
        filesss = fii.save(image.name, image)
        total_qty = request.POST['total_qty']
        net_qty = request.POST['total_qty']
        farmer_name = request.POST['farmer_name']
        farmer_amount = request.POST['farmer_amount']

        se = Product()
        # se.user=user
        se.product_name = product_name
        se.image=filesss
        se.price = price
        se.desc = desc
        se.total_qty = total_qty
        se.net_qty = net_qty
        se.farmer_name = farmer_name
        se.farmer_amount = farmer_amount
        se.sale_amount = int(net_qty)*int(price)
        se.percentage = (int(se.sale_amount)-int(farmer_amount))/100
        se.status = 'product added'
        se.save()

        return redirect(request.META['HTTP_REFERER'], {'message': "product successfully added "})

class View_Product(LoginRequiredMixin,TemplateView):
    template_name = 'staff/productview.html'
    def get_context_data(self, **kwargs):
        context = super(View_Product, self).get_context_data(**kwargs)
        view_pp = Product.objects.all()
        context['view_pp'] = view_pp
        return context
    
class Reject(View):
    def dispatch(self, request, *args, **kwargs):
        id = request.GET['id']
        Product.objects.get(id=id).delete()
        return redirect(request.META['HTTP_REFERER'])

class View_confirm_order(LoginRequiredMixin,TemplateView):
    template_name = 'staff/view_order.html'

    def get_context_data(self, **kwargs):

        pro = Cart.objects.filter(payment='paid')
        context = {
            'pro': pro,
        }
        return context

class AppliedServicesview(LoginRequiredMixin,TemplateView):
    template_name = 'staff/appliedservice.html'

    def get_context_data(self, **kwargs):
        context = super(AppliedServicesview, self).get_context_data(**kwargs)

        app = Application.objects.filter(status='applied')
        context['app'] = app

        return context
    

class ApproveView(View):
    def dispatch(self, request, *args, **kwargs):
        id = self.request.GET['id']
        accept = Application.objects.get(pk=id)
        accept.status = 'Approve'
        accept.save()
        return redirect('/staff/appliedserviceview')
    

class RejectView(View):
    def dispatch(self, request, *args, **kwargs):
        id = self.request.GET['id']
        reject = Application.objects.get(pk=id)
        reject.status = 'Re apply'
        reject.save()
        return redirect('/staff/appliedserviceview')
