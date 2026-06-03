"""
URL configuration for fsp project.

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/5.2/topics/http/urls/
Examples:
Function views
    1. Add an import:  from my_app import views
    2. Add a URL to urlpatterns:  path('', views.home, name='home')
Class-based views
    1. Add an import:  from other_app.views import Home
    2. Add a URL to urlpatterns:  path('', Home.as_view(), name='home')
Including another URLconf
    1. Import the include() function: from django.urls import include, path
    2. Add a URL to urlpatterns:  path('blog/', include('blog.urls'))
"""
from django.contrib import admin
from django.urls import path
from fsp import views 
from store import views as store_views
from django.conf import settings
from django.conf.urls.static import static

urlpatterns = [
    path('', views.home_view, name='root'),
    path('admin/', admin.site.urls),
    path('indexs/',views.index),
    path('about-us',views.about),
    # path('home/',views.HomeView),
    path("page/<int:pageid>/",views.pageNumber),
    path('home/', views.dynamic_view, name='dynamic'),
    path('services/', views.services_view, name='services'),
    path('inverterShop/', store_views.inverter_shop, name='inverterShop'),
    path('solarShop/', store_views.solar_shop, name='solarShop'),
    path('batteryShop/', store_views.battery_shop, name='batteryShop'),
    
    # Authentication URLs
    path('signup/', store_views.signup_view, name='signup'),
    path('login/', store_views.login_view, name='login'),
    path('logout/', store_views.logout_view, name='logout'),

    # Store URLs
    path('admin-panel/', store_views.admin_panel, name='admin_panel'),
    path('admin-panel/delete/<int:product_id>/', store_views.delete_product, name='delete_product'),
    path('admin-panel/edit/<int:product_id>/', store_views.edit_product, name='edit_product'),
    path('admin-panel/delete-orders/<int:user_id>/', store_views.delete_order_group, name='delete_order_group'),
    path('admin-panel/delete-message/<int:message_id>/', store_views.delete_contact_message, name='delete_contact_message'),
    
    # Cart and Order URLs
    path('add-to-cart/<int:product_id>/', store_views.add_to_cart, name='add_to_cart'),
    path('get-cart/', store_views.get_cart_items, name='get_cart_items'),
    path('remove-from-cart/<int:item_id>/', store_views.remove_from_cart, name='remove_from_cart'),
    path('place-order/', store_views.place_order, name='place_order'),
    
    # Chatbot URL
    path('chatbot/message/', store_views.chatbot_message, name='chatbot_message'),
    
    # Contact Form URL
    path('contact/submit/', store_views.submit_contact_form, name='submit_contact_form'),
] + static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)
    


