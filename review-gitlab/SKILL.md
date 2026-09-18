---
name: review-gitlab
description: Код ревью MR gitlab.bankalliance.ua, использовать в запросах - сделай ревью кода по <URL> таска <TASK-ID>
---

# Review Gitlab

## Overview

Возьми URL из промта и запусти скрипт python3 gitlab_diff_v2.py <URL> > /tmp/gitlab_mr<RND>.diff
Результат работы скрипта это diff изменений и последняя строка - наименование git branch на которую создан MR, в дальнейших инструкциях используй эту branch
Если результат работы скрипта отличается от примера или завершился ошибкой или Target branch: is none,  запроси diff в диалоге.
в дальнейших инструкциях используй diff  из /tmp/gitlab_mr.diff
посмотри текст комментариев коммитов, если они имеют вид [ID-TASK] text text (например [AF-437] add tests), и ID-TASK выглядит например CRM-#### AF-#### и подобные, если ID-TASK в комментариях несколько разных, выбери один который встречается больше всего и скажи об этом факте, обязательно запусти jira_get_content.py ID-TASK > /tmp/jira_task.txt  для получения описания задачи;
 если Jira недоступна/нужна эскалация — остановись и попроси разрешение, не продолжай ревью вслепую
Далее в инструкциях используй текст задачи (таски) из /tmp/jira_task<RND>.txt
Обязательно переключи локальный git на полученную branch перед ревью и сделай git pull
Используй полученный diff и текст таски для ревью кода по промту
При запуске скриптов сразу запрашивай сетевой доступ к необходимым ресурсам без песочницы
где <RND> - случайные пять символов

## Structuring This Skill

Сделай ревью кода MR для URL выше, используй текст таски если он есть для проверки соответствия изменений условиям задачи
используй references/review_struct.md для инструкций проведения ревью, выведи в отдельных блоках:
- проблемы
- рекомендации на что обратить внимание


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
Commits:
0a09a910 - [AF-437] add test data
4c60c673 - [AF-437] add tests
2433504d - [AF-437] add test command
d308d0ca - [AF-437] add /execute_request/block/history/client BE endpoint
где Target branch - ветка на которую сделан MR
блок Commits содержит список коммитов в MR

пример запуска скрипта 
python3 jira_get_content.py AF-208

пример ответа
PHP| Поля у масиві validatorManualFields не перетворювати у camelCase формат
Task Description (AF-208):
В рамках задачі необхідно: Запит  Alert@getManualModels  -    У респонсі у масиві  validatorManualFields  не перетворювати поля у camelCase формат, залишати  snake_case Запит  Alert@createManual  -    У реквесті у масиві  validatorManualFields  приймати поля у форматі  snake_case

---

**Not every skill requires all three types of resources.**
