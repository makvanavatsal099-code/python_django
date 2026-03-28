from django.urls import path
from.import views
from django.contrib.auth import views as auth_views


urlpatterns =[

    # path('',views.great),
    # path('home',views.home),
    # path('about',views.about),
    # path('service',views.service),
    # path('contact',views.contact),

    path('',views.indexs, name='index.html'),
    path('contact',views.contact, name='contact.html'),
    path('shop',views.shop, name='shop.html'),
    path('testimonial',views.testimonial, name='testimonial.html'),
    path('why',views.why, name='why.html'),

    path('login',views.login_user, name='login'),
    path('logout_user',views.logout_user, name='logout'),
    path('register',views.register_user, name='register'),
    path('profile_user',views.profile_user, name='profile'),
    path('edit_profile_user',views.edit_profile, name='edit_profile_user'),
    path('change_password/', views.change_password, name='change_password'),
    path('reset_password/', 
         auth_views.PasswordResetView.as_view(template_name="password_reset.html"), 
         name="reset_password"),
    path('reset_password_sent/', 
         auth_views.PasswordResetDoneView.as_view(template_name="password_reset_sent.html"), 
         name="password_reset_done"),
    path('reset/<uidb64>/<token>/', auth_views.PasswordResetConfirmView.as_view(), name="password_reset_confirm"),
    path('reset_password_complete/', 
         auth_views.PasswordResetCompleteView.as_view(template_name="password_reset_complete.html"), 
         name="password_reset_complete"),

         path('success', views.success, name='payment_status'),
     path('Book', views.book, name='book.html'),
 
]