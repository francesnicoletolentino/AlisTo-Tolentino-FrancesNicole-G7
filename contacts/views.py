
from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from django.db import transaction

from students.models import StudentProfile
from .models import EmergencyContact
from .forms import EmergencyContactForm


@login_required
def contact_list(request):
    student = get_object_or_404(
        StudentProfile,
        user=request.user
    )

    contacts = EmergencyContact.objects.filter(
        student=student
    ).order_by('-is_primary', 'contact_name')

    return render(request, 'contacts/contact_list.html', {
        'contacts': contacts
    })


@login_required
def contact_create(request):
    student = get_object_or_404(
        StudentProfile,
        user=request.user
    )

    if request.method == 'POST':
        form = EmergencyContactForm(request.POST)

        if form.is_valid():
            contact = form.save(commit=False)
            contact.student = student

            with transaction.atomic():
                if contact.is_primary:
                    EmergencyContact.objects.filter(
                        student=student
                    ).update(is_primary=False)

                contact.save()

            messages.success(
                request,
                'Emergency contact added successfully.'
            )

            return redirect('contact_list')

        messages.error(
            request,
            'Please correct the errors in the form.'
        )

    else:
        form = EmergencyContactForm()

    return render(request, 'contacts/contact_form.html', {
        'form': form,
        'page_title': 'Add Emergency Contact',
        'button_text': 'Save Contact'
    })


@login_required
def contact_update(request, contact_id):
    student = get_object_or_404(
        StudentProfile,
        user=request.user
    )

    contact = get_object_or_404(
        EmergencyContact,
        id=contact_id,
        student=student
    )

    if request.method == 'POST':
        form = EmergencyContactForm(
            request.POST,
            instance=contact
        )

        if form.is_valid():
            updated_contact = form.save(commit=False)

            with transaction.atomic():
                if updated_contact.is_primary:
                    EmergencyContact.objects.filter(
                        student=student
                    ).exclude(
                        id=contact.id
                    ).update(is_primary=False)

                updated_contact.save()

            messages.success(
                request,
                'Emergency contact updated successfully.'
            )

            return redirect('contact_list')

        messages.error(
            request,
            'Please correct the errors in the form.'
        )

    else:
        form = EmergencyContactForm(instance=contact)

    return render(request, 'contacts/contact_form.html', {
        'form': form,
        'page_title': 'Edit Emergency Contact',
        'button_text': 'Save Changes'
    })


@login_required
def contact_delete(request, contact_id):
    student = get_object_or_404(
        StudentProfile,
        user=request.user
    )

    contact = get_object_or_404(
        EmergencyContact,
        id=contact_id,
        student=student
    )

    if request.method == 'POST':
        contact.delete()

        messages.success(
            request,
            'Emergency contact deleted successfully.'
        )

        return redirect('contact_list')

    return render(request, 'contacts/contact_confirm_delete.html', {
        'contact': contact
    })
