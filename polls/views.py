from django.http import HttpResponseRedirect
from django.shortcuts import get_object_or_404, render
from django.urls import reverse
from django.views import generic
from django.utils import timezone
from polls.models import Choice, Question
import logging


logger = logging.getLogger(__name__)


class IndexView(generic.ListView):
    template_name = 'polls/index.html'
    context_object_name = 'latest_question_list'

    def get_queryset(self):
        try:
            queryset = Question.objects.filter(
                pub_date__lte=timezone.now()
            ).order_by('-pub_date')[:5]

            logger.debug(f"IndexView: {queryset.count()} questions chargées")
            return queryset

        except Exception:
            logger.exception("Erreur lors du chargement des questions (IndexView)")
            return Question.objects.none()




class DetailView(generic.DetailView):
    model = Question
    template_name = 'polls/detail.html'

    def get_queryset(self):
        try:
            queryset = Question.objects.filter(pub_date__lte=timezone.now())
            logger.debug("DetailView: queryset chargé avec succès")
            return queryset

        except Exception:
            logger.exception("Erreur dans DetailView")
            return Question.objects.none()


class ResultsView(generic.DetailView):
    model = Question
    template_name = 'polls/results.html'

    def get_object(self):
        try:
            obj = super().get_object()
            logger.info(f"Affichage des résultats pour Question ID={obj.id}")
            return obj

        except Exception:
            logger.exception("Erreur lors de l'affichage des résultats")
            raise



def vote(request, question_id):
    try:
        question = get_object_or_404(Question, pk=question_id)

        choice_id = request.POST.get('choice')
        if not choice_id:
            logger.warning(f"Aucun choix sélectionné pour Question ID={question_id}")
            raise ValueError("Vous devez sélectionner un choix.")

        selected_choice = question.choice_set.get(pk=choice_id)
        selected_choice.votes += 1
        selected_choice.save()

        logger.info(
            f"Vote enregistré | Question={question.id} | Choice={selected_choice.id}"
        )

        return HttpResponseRedirect(
            reverse('polls:results', args=(question.id,))
        )

    except ValueError as ve:
        return render(request, 'polls/detail.html', {
            'question': question,
            'error_message': str(ve),
        })

    except Choice.DoesNotExist:
        logger.error(
            f"Choice inexistant | Question ID={question_id}"
        )
        return render(request, 'polls/detail.html', {
            'question': question,
            'error_message': "Choix invalide.",
        })

    except Exception:
        logger.exception(
            f"Erreur inattendue lors du vote | Question ID={question_id}"
        )
        return render(request, 'polls/detail.html', {
            'question': question,
            'error_message': "Une erreur interne est survenue.",
        })
