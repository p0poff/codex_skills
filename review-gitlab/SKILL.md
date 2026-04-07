---
name: review-gitlab
description: Код ревью MR gitlab.bankalliance.ua, использовать в запросах - сделай ревью кода по <URL> 
---

# Review Gitlab

## Overview

Возьми URL из промта и запусти скрипт python3 gitlab_diff_v2.py <URL>
Результат работы скрипта это diff изменений и последняя строка - ветка git на которую создан MR
Переключи локальный git на полученную ветку перед ревью и сделай git pull
Используй полученный diff для ревью кода по промту

## Structuring This Skill

Сделай ревью кода MR для URL выше, обрати внимание на соответствие типов параметров со значениями, проверки на null, банальные ошибки и забытые дебаги, нарушение логики проверь использование make для DI  вне контроллеров, 
проверяй что формирование запросов в БД даже неявное через bilder должно происходить только в репозитории той модели с которой формируется запрос,
попутно проверь и рядом с изменениями код на теже проблемы,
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



---

**Not every skill requires all three types of resources.**
