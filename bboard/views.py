from django.contrib.auth.decorators import permission_required
from django.core.paginator import Paginator
from django.http import HttpResponseRedirect, JsonResponse
from django.shortcuts import render, get_object_or_404, get_list_or_404
from django.urls import reverse, reverse_lazy
from django.views.decorators.http import require_http_methods
from django.views.generic import CreateView, UpdateView, DeleteView
from django.views.generic.list import ListView
from django.views.generic.detail import DetailView
from django.contrib.auth import get_user
from django.contrib.auth.mixins import import LoginRequiredMixin
from .forms import BbForm, ImgForm
from .models import Bb, Rubric
from django.db import models
from django.shortcuts import render, redirect
from .forms import DocumentForm


def upload_file(request):
    if request.method == 'POST':
        form = DocumentForm(request.POST, request.FILES)
        if form.is_valid():
            form.save()
            return redirect('upload_file')
    else:
        form = DocumentForm()
    return render(request, 'upload.html', {'form': form})









class BbCreateView(LoginRequiredMixin, CreateView):
    template_name = 'bboard/bb_create.html'
    form_class = BbForm







@permission_required('bboard.change_bb')
def edit




def index(request):
    if request.user.is_authenticated:
        pass

    current_user = get_user(request)
    if current_user.is_authenticated:
        pass







def index(request):
    rubrics = Rubric.objects.all()
    bbs = Bb.objects.all()

    paginator = Paginator(bbs, 3)
    page = paginator.get_page(request.GET.get('page'))

    context = {
        'bbs': page.object_list,
        'page': page,
        'rubrics': rubrics
    }
    return render(request, 'index.html', context)


# ---------- Объявления по рубрике ----------
def by_rubric(request, rubric_id):
    rubrics = Rubric.objects.all()
    current_rubric = get_object_or_404(Rubric, pk=rubric_id)
    bbs = Bb.objects.filter(rubric=current_rubric)

    context = {
        'bbs': bbs,
        'rubrics': rubrics,
        'current_rubric': current_rubric
    }
    return render(request, 'by_rubric.html', context)


# ---------- Создание объявления (CBV) ----------
class BbCreateView(CreateView):
    model = Bb
    form_class = BbForm
    template_name = 'bboard/bb_form.html'

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['rubrics'] = Rubric.objects.all()
        return context

    def get_success_url(self):
        return reverse(
            'bboard:by_rubric',
            kwargs={'rubric_id': self.object.rubric.pk}
        )


# ---------- Редактирование объявления ----------
class BbEditView(UpdateView):
    model = Bb
    form_class = BbForm
    template_name = 'bboard/bb_form.html'
    success_url = reverse_lazy('bboard:index')

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['rubrics'] = Rubric.objects.all()
        return context


# ---------- Удаление объявления ----------
class BbDeleteView(DeleteView):
    model = Bb
    template_name = 'bboard/bb_delete.html'
    success_url = reverse_lazy('bboard:index')

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['rubrics'] = Rubric.objects.all()
        return context


# ---------- Список объявлений по рубрике (CBV) ----------
class BbRubricBbsView(ListView):
    context_object_name = 'bbs'
    template_name = 'by_rubric.html'

    def get_queryset(self):
        return Bb.objects.filter(rubric=self.kwargs['rubric_id'])

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['rubrics'] = Rubric.objects.all()
        context['current_rubric'] = get_object_or_404(
            Rubric, pk=self.kwargs['rubric_id']
        )
        return context


# ---------- Детальный просмотр ----------
class BbDetailView(DetailView):
    model = Bb
    template_name = 'bb_detail.html'

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['rubrics'] = Rubric.objects.all()
        return context


# ---------- Добавление объявления (FBV) ----------
def add(request):
    form = BbForm()
    return render(request, 'add.html', {'form': form})


@require_http_methods(['GET', 'POST'])
def add_and_save(request):
    rubrics = get_list_or_404(Rubric)

    if request.method == 'POST':
        form = BbForm(request.POST)
        if form.is_valid():
            bb = form.save()
            return HttpResponseRedirect(
                reverse('bboard:by_rubric',
                        kwargs={'rubric_id': bb.rubric.pk})
            )
    else:
        form = BbForm()

    return render(request, 'add.html', {'form': form, 'rubrics': rubrics})


# ---------- Детальный просмотр (FBV) ----------
def bb_detail(request, bb_id):
    bb = get_object_or_404(Bb, pk=bb_id)
    return render(request, 'bb_detail.html', {'bb': bb})





def add_imgg(request):
    if request.methood == 'POST':
        form = ImgForm(request.POST, request.FILES)
        if form.is_valid():
            form.save()
            return HttpResponseRedirect(reverse(('bboard:index'))










def api_rubrics(request):
                if request.method == 'GET':
                    rubrics = Rubric.objects.all()
                    serializer = RubricSerializer(rubrics, many=True)
                    return JsonResponse(serializer.data, safe=False)




