from django.contrib.auth.models import User
from django.shortcuts import redirect, render
from django.views import View
from django.views.generic import TemplateView
from django.contrib.auth.mixins import LoginRequiredMixin
from e_panchayath_app.models import Application, Citizen, Service, Staff,Product

class Indexview(LoginRequiredMixin,TemplateView):
    template_name = 'admin/index.html'
    
class Citizen_tableview(LoginRequiredMixin,TemplateView):
    template_name = 'admin/citizen_table.html'
    
    def get_context_data(self, **kwargs):
        context = super(Citizen_tableview,self).get_context_data(**kwargs)

        citizen = Citizen.objects.all()
        #user=service_provider.objects.all()
        context['citizen'] = citizen
        return context

class Staff_tableview(LoginRequiredMixin,TemplateView):
    template_name = 'admin/staff_table.html'
    
    def get_context_data(self, **kwargs):
        context = super(Staff_tableview,self).get_context_data(**kwargs)

        staff = Staff.objects.all()
        #user=service_provider.objects.all()
        context['staff'] = staff
        return context
    
class AddServiceView(LoginRequiredMixin,TemplateView):
    template_name = 'admin/create_service.html'   

    def post(self, request, *args, **kwargs):

        name = request.POST['service']
        fe = Service()

        fe.service= name
        fe.save()
        return render(request, 'admin/index.html', {'message': "Successfully added"})
    
class AppliedServicesview(LoginRequiredMixin,TemplateView):
    template_name = 'admin/appliedservice.html'

    def get_context_data(self, **kwargs):
        context = super(AppliedServicesview, self).get_context_data(**kwargs)

        app = Application.objects.all()
        context['app'] = app

        return context
    

class View_Product(LoginRequiredMixin,TemplateView):
    template_name = 'admin/productview.html'
    def get_context_data(self, **kwargs):
        context = super(View_Product, self).get_context_data(**kwargs)
        view_pp = Product.objects.all()
        context['view_pp'] = view_pp
        return context

class RejectView(View):
    def dispatch(self, request, *args, **kwargs):
        id = request.GET['id']
        Product.objects.get(id=id).delete()
        return redirect(request.META['HTTP_REFERER'], {'message':"Rejected"})