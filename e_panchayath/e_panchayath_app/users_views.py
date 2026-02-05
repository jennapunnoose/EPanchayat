from django.shortcuts import redirect, render
from django.contrib.auth.models import User
from django.views import View
from django.views.generic import TemplateView
from django.core.files.storage import FileSystemStorage
from e_panchayath_app.models import Citizen, Product, Service,Application,Cart
from django.contrib.auth.mixins import LoginRequiredMixin

class Indexview(LoginRequiredMixin,TemplateView):
    template_name = 'users/index.html'

class Serviceview(LoginRequiredMixin,TemplateView):
    template_name = 'users/apply_service.html'
    
    def get_context_data(self, **kwargs):
        context = super(Serviceview,self).get_context_data(**kwargs)

        serve = Service.objects.all()
        
        context['serve'] = serve
        return context  

class RequestView(View):
    def dispatch(self,request,*args,**kwargs):
        re = Request.objects.get(user_id=self.request.user.id)

        pid = request.GET['id']
        r=Service.objects.get(pk=pid)
        c = Request()
        c.service_id=pid
        c.save()

        return render(request, 'users/index.html', {'message': "Successfully added"})
    
class UpdateProfile(LoginRequiredMixin,TemplateView):
    template_name = 'users/update_profile.html'

    def get_context_data(self, **kwargs):
        context = super(UpdateProfile, self).get_context_data(**kwargs)
        usid = self.request.user.id

        view_cust = Citizen.objects.get(user_id=usid)
        print(view_cust)

        context['view_cust'] = view_cust
        return context
    
    def post(self, request, *args, **kwargs):

        if request.POST['profile'] == "pass":
            id = request.POST['id']
            password = request.POST['password']
            us = User.objects.get(pk=id)

            us.set_password(password)

            us.save()
        else:
            address1 = request.POST['address1']
            address2 = request.POST['address2']
            id = request.POST['id']
            # email = request.POST['email']
            number = request.POST['number']
            # date = request.POST['date']
            name = request.POST['name']
            pincode = request.POST['pincode']
            panchayat = request.POST['panchayat']
            
            reg = Citizen.objects.get(user=id)

            reg.address_line1 = address1
            reg.address_line2 = address2          
            reg.mobile = number
            # reg.birth_date = date           
            reg.pincode = pincode
            reg.panchayat = panchayat
            reg.save()
            us = User.objects.get(pk=id)
            # us.username = email
            # us.email = email
            us.first_name = name
            us.save()

        messages = "Update Successful."
        return render(request, 'users/index.html', {'messages': "Update Successful"})

class ApplyApplication(LoginRequiredMixin,TemplateView):
    template_name = 'users/application_form.html' 
    
    def get_context_data(self, **kwargs):
        context = super(ApplyApplication, self).get_context_data(**kwargs)
        service = Service.objects.all()
        context['service'] = service
        return context  

    def post(self, request, *args, **kwargs):
        re = Citizen.objects.get(user_id=self.request.user.id)
        # user = User.objects.get(pk=self.request.user.id)
        image = request.FILES['image']
        ob=FileSystemStorage()
        obj=ob.save(image.name, image)
        service = request.POST['service']
        fname = request.POST['fname']
        email = request.POST['email']
        mobile = request.POST['number']
        # qualification = request.POST['qualification']
        gender = request.POST['gender']
        marital = request.POST['marital']
        dob = request.POST['date']
        address1 = request.POST['address1']
        address2 = request.POST['address2']
        country = request.POST['country']
        state = request.POST['state']
        district = request.POST['district']
        pincode = request.POST['pincode']
        # panchayat = request.POST['panchayat']
        # ward = request.POST['ward']
        # password = request.POST['password']

       
        reg = Application()
        
        
        reg.image=obj
        reg.service_id=service
        reg.user_id = re.id
        reg.fname = fname
        reg.email = email
        reg.mobile = mobile
        # reg.qualification = qualification
        reg.gender = gender
        reg.marital_status = marital
        reg.birth_date = dob
        reg.address_line1 = address1
        reg.address_line2 = address2
        reg.country = country
        reg.state = state
        reg.district = district  
        reg.pincode = pincode
        # reg.panchayat = panchayat
        # reg.ward = ward
        # reg.password = password
        reg.status='applied'
        reg.save()
        return render(request, 'users/index.html', {'message': "Successfully applied"})
    
class AppliedServicesStatusView(LoginRequiredMixin,TemplateView):
    template_name = 'users/application_status.html'

    def get_context_data(self, **kwargs):
        context = super(AppliedServicesStatusView, self).get_context_data(**kwargs)
        re = Citizen.objects.get(user_id=self.request.user.id)

        apps = Application.objects.filter(user_id=re.id)
        context['apps'] = apps

        return context
    
class View_Productgallery(LoginRequiredMixin,TemplateView):
    template_name = 'users/productgallery.html'
    def get_context_data(self, **kwargs):
        context = super(View_Productgallery, self).get_context_data(**kwargs)
        view_pp = Product.objects.all()
        context['view_pp'] = view_pp
        return context

class UpdateCartView(LoginRequiredMixin,TemplateView):
    template_name = 'users/product_view.html'
    def get_context_data(self, **kwargs):
        context = super(UpdateCartView, self).get_context_data(**kwargs)
        id1=self.request.GET['id']
        view_pp = Product.objects.filter(id=id1)
        context['cart'] = view_pp
        return context 

class CartView(View):
    def dispatch(self, request, *args, **kwargs):
        id1 = request.POST['id'] 
        qty = request.POST['qty']
        pr = Product.objects.get(id=id1)
        price=pr.price
        total_qty = pr.total_qty
        
        a=int(total_qty)-int(qty)

        if a < 0:
            print("Insufficient Quantity")
            return render(request, 'users/productgallery.html', {'message': "Product unavailable"})
        else:
            total_qty = int(total_qty) - int(qty)
            amount = int(price)* int(qty)
            pr.total_qty = total_qty
            pr.save()
            re = Citizen.objects.get(user_id = self.request.user.id)
            reg = Cart()
        
            reg.product_id = pr.id
            reg.citizen_id = re.id
            reg.price = pr.price 
            reg.total_qty = total_qty
            reg.qty = qty  
            reg.amount = amount  
            reg.status = 'added'  
            reg.payment = 'Not Paid'     
            reg.save()    
            return redirect("/users/view_cart")

class View_Cart(LoginRequiredMixin,TemplateView):
    template_name = 'users/cart_view.html'
    def get_context_data(self, **kwargs):
        context = super(View_Cart, self).get_context_data(**kwargs)
        user = Citizen.objects.get(user_id=self.request.user.id)
        ct = Cart.objects.filter(status='added', citizen_id=user.id)
        total = 0
        for i in ct:
            total = total + int(i.amount)

        context['view'] = ct
        context['asz'] = total

        return context

class Payment(LoginRequiredMixin,TemplateView):
    template_name = 'users/payment.html'

    def get_context_data(self, **kwargs):
        context = super(Payment, self).get_context_data(**kwargs)
        user = Citizen.objects.get(user_id=self.request.user.id)
        ct = Cart.objects.filter(status='added', citizen_id=user.id)

        total = 0
        for i in ct:
            total = total + int(i.amount)

        context['view'] = ct
        context['asz'] = total

        return context


class chpayment(LoginRequiredMixin,TemplateView):
    def dispatch(self,request,*args,**kwargs):

        user = Citizen.objects.get(user_id=self.request.user.id)


        ch = Cart.objects.filter(citizen_id=user.id,status='added')


        print(ch)
        for i in ch:
            i.payment = 'paid'
            i.status = 'paid'
            i.save()
        return redirect("/users")


class View_confirm_order(LoginRequiredMixin,TemplateView):
    template_name = 'users/view_order.html'

    def get_context_data(self, **kwargs):
        user = Citizen.objects.get(user_id=self.request.user.id)

        pro = Cart.objects.filter(citizen_id=user.id, payment='paid')
        context = {
            'pro': pro,
        }
        return context


class cancel_order(LoginRequiredMixin,TemplateView):

    def dispatch(self,request,*args,**kwargs):
        id = request.GET['id']
        id1=request.GET['id1']
        order=Cart.objects.get(pk=id)
        total_qty=order.total_qty
        qty=order.qty
        product = Product.objects.get(pk=id1)
        product.total_qty=int(total_qty)+int(qty)
        product.save()
        Cart.objects.get(id=id).delete()
        return redirect("/users/view_cart")