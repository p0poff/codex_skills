---
name: review-gitlab
description: Код ревью MR gitlab.bankalliance.ua, использовать в запросах - сделай ревью кода по <URL> таска <TASK-ID>
---

# Review Gitlab

## Overview

Возьми URL из промта и запусти скрипт python3 gitlab_diff_v2.py <URL> > /tmp/gitlab_mr.diff
Результат работы скрипта это diff изменений и последняя строка - наименование git branch на которую создан MR, в дальнейших инструкциях используй эту branch
Если результат работы скрипта отличается от примера или завершился ошибкой или Target branch: is none,  запроси diff в диалоге.
в дальнейших инструкциях используй diff  из /tmp/gitlab_mr.diff
 если передан ID-TASK например CRM-#### AF-#### и подобные, обязательно запусти jira_get_content.py ID-TASK > /tmp/jira_task.txt  для получения описания задачи; 
 если Jira недоступна/нужна эскалация — остановись и попроси разрешение, не продолжай ревью вслепую
Далее в инструкциях используй текст задачи (таски) из /tmp/jira_task.txt
Обязательно переключи локальный git на полученную branch перед ревью и сделай git pull
Используй полученный diff и текст таски для ревью кода по промту

## Structuring This Skill

Сделай ревью кода MR для URL выше, обрати внимание на соответствие типов параметров со значениями, проверки на null, банальные ошибки и забытые дебаги, нарушение логики проверь использование make для DI  вне контроллеров, 
проверяй что формирование запросов в БД даже неявное через bilder должно происходить только в репозитории той модели с которой формируется запрос,
если добавляются новые публичные методы в классы что имплементируют интерфейсы, проверь как они используются, если класс привызове нового метода используется как интерфейс, убедись что метод добавлен во все классы реализующие интерфейс.
попутно проверь и рядом с изменениями код на теже проблемы, используй текст таски если он есть для проверки соответствия изменений условиям задачи
в ответе дай только проблемы


### scripts/
пример запуска скрипта
python3 gitlab_diff_v2.py https://gitlab.bankalliance.ua/php/ih/-/merge_requests/5

пример ответа
--- a/requirements.txt
+++ b/requirements.txt
@@ -1,4 +1,3 @@
 Flask==3.*
 python-dotenv==1.*
 requests==2.*
-Pillow==10.*
\ No newline at end of file



Target branch: devops_new
где Target branch - ветка на которую сделан MR

пример запуска скрипта 
python3 jira_get_content.py AF-208

пример ответа
PHP| Поля у масиві validatorManualFields не перетворювати у camelCase формат
Task Description (AF-208):
В рамках задачі необхідно: Запит  Alert@getManualModels  -    У респонсі у масиві  validatorManualFields  не перетворювати поля у camelCase формат, залишати  snake_case Запит  Alert@createManual  -    У реквесті у масиві  validatorManualFields  приймати поля у форматі  snake_case

---

**Not every skill requires all three types of resources.**
