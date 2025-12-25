from django.views.generic import ListView, DetailView, CreateView, UpdateView, DeleteView
from django.urls import reverse_lazy
from .models import Bb, Rubric
from .forms import BbForm


class IndexView(ListView):
    model = Bb
    template_name = 'index.html'
    context_object_name = 'bbs'

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['rubrics'] = Rubric.objects.all()
        return context

class BbRubricBbsView(ListView):
    model = Bb
    template_name = 'by_rubric.html'
    context_object_name = 'bbs'

    def get_queryset(self):
        return Bb.objects.filter(rubric=self.kwargs['rubric_id'])

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['rubrics'] = Rubric.objects.all()
        context['current_rubric'] = Rubric.objects.get(pk=self.kwargs['rubric_id'])
        return context


class BbDetailView(DetailView):
    model = Bb
    template_name = 'bb_detail.html'

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['rubrics'] = Rubric.objects.all()
        return context


class BbCreateView(CreateView):
    model = Bb
    form_class = BbForm
    template_name = 'add.html'

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['rubrics'] = Rubric.objects.all()
        return context

    def get_success_url(self):
        return reverse_lazy('bboard:by_rubric', kwargs={'rubric_id': self.object.rubric.pk})


class BbEditView(UpdateView):
    model = Bb
    form_class = BbForm
    template_name = 'edit.html'

    def get_success_url(self):
        return reverse_lazy('bboard:detail', kwargs={'pk': self.object.pk})


class BbDeleteView(DeleteView):
    model = Bb
    template_name = 'delete.html'

    def get_success_url(self):
        return reverse_lazy('bboard:by_rubric', kwargs={'rubric_id': self.object.rubric.pk})
