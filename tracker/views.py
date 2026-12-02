from django.contrib import messages
from django.contrib.auth import login
from django.contrib.auth.forms import UserCreationForm
from django.contrib.auth.mixins import LoginRequiredMixin
from django.db.models import Sum
from django.shortcuts import redirect, render
from django.urls import reverse_lazy
from django.views.generic import CreateView, DeleteView, ListView, UpdateView

from .forms import ExpenseForm
from .models import Expense


def register(request):
    if request.method == "POST":
        form = UserCreationForm(request.POST)
        if form.is_valid():
            user = form.save()
            login(request, user)
            return redirect("expense_list")
    else:
        form = UserCreationForm()
    return render(request, "registration/register.html", {"form": form})


class OwnerQuerysetMixin(LoginRequiredMixin):
    """Each user can only see and change their own expenses."""

    def get_queryset(self):
        return Expense.objects.filter(user=self.request.user)


class ExpenseListView(OwnerQuerysetMixin, ListView):
    model = Expense
    template_name = "tracker/expense_list.html"
    context_object_name = "expenses"

    def get_queryset(self):
        qs = super().get_queryset()
        category = self.request.GET.get("category")
        if category:
            qs = qs.filter(category=category)
        return qs

    def get_context_data(self, **kwargs):
        ctx = super().get_context_data(**kwargs)
        ctx["total"] = self.object_list.aggregate(t=Sum("amount"))["t"] or 0
        labels = dict(Expense.CATEGORIES)
        by_cat = (
            Expense.objects.filter(user=self.request.user)
            .values("category")
            .annotate(total=Sum("amount"))
            .order_by("-total")
        )
        ctx["by_category"] = [(labels[r["category"]], r["total"]) for r in by_cat]
        ctx["categories"] = Expense.CATEGORIES
        ctx["selected"] = self.request.GET.get("category", "")
        return ctx


class ExpenseCreateView(LoginRequiredMixin, CreateView):
    model = Expense
    form_class = ExpenseForm
    template_name = "tracker/expense_form.html"
    success_url = reverse_lazy("expense_list")

    def form_valid(self, form):
        form.instance.user = self.request.user
        messages.success(self.request, "Expense added.")
        return super().form_valid(form)


class ExpenseUpdateView(OwnerQuerysetMixin, UpdateView):
    form_class = ExpenseForm
    template_name = "tracker/expense_form.html"
    success_url = reverse_lazy("expense_list")

    def form_valid(self, form):
        messages.success(self.request, "Expense updated.")
        return super().form_valid(form)


class ExpenseDeleteView(OwnerQuerysetMixin, DeleteView):
    template_name = "tracker/expense_confirm_delete.html"
    success_url = reverse_lazy("expense_list")

    def form_valid(self, form):
        messages.success(self.request, "Expense deleted.")
        return super().form_valid(form)
