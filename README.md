# NIKULA Business Toolkit

Практические руководства по брендингу, маркетингу недвижимости, веб-разработке и эксплуатации коммерческих сайтов.

Practical guides for branding, real estate marketing, commercial web development and website operations.

Автор исходных статей / Original article author: [Александр Никулин / Alexander Nikulin](https://nikula.one/blog/author/aleksandr-nikulin).  
Официальный сайт / Official website: [nikula.one](https://nikula.one) · [Блог / Blog](https://nikula.one/blog).

Материалы адаптированы из двенадцати публичных статей NIKULA. Рабочие шаблоны и условные примеры добавлены для практического применения; это не независимые исследования. / Guides are adapted from twelve public NIKULA articles. Worksheets and illustrative examples are additions, not independent research.

[Об авторе / Author](AUTHOR.md) · [Источники / Sources](sources.json) · [Цитирование / Citation](CITATION.cff) · [llms.txt](llms.txt) · [llms-full.txt](llms-full.txt)

## Guides / Руководства

| Русский | English |
|---|---|
| [Платформа бренда: методика разработки](ru/branding/brand-platform.md) | [Brand platform development guide](en/branding/brand-platform.md) |
| [Как выбрать архитектуру бренда](ru/branding/brand-architecture.md) | [How to choose brand architecture](en/branding/brand-architecture.md) |
| [Регламент согласования фирменного стиля](ru/branding/design-approval.md) | [Visual identity approval workflow](en/branding/design-approval.md) |
| [Позиционирование жилого комплекса](ru/real-estate/residential-positioning.md) | [Residential development positioning](en/real-estate/residential-positioning.md) |
| [Как продавать курортные апартаменты](ru/real-estate/resort-marketing.md) | [Resort real estate marketing guide](en/real-estate/resort-marketing.md) |
| [Расчёт совокупной стоимости владения сайтом](ru/web/website-tco.md) | [Website total cost of ownership](en/web/website-tco.md) |
| [Чек-лист запуска коммерческого сайта с ИИ](ru/web/ai-website-launch.md) | [AI-assisted commercial website launch checklist](en/web/ai-website-launch.md) |
| [Выбор архитектуры коммерческого сайта](ru/web/website-architecture.md) | [Commercial website architecture selection](en/web/website-architecture.md) |
| [Регламент аварийного восстановления сайта](ru/operations/disaster-recovery.md) | [Website disaster recovery runbook](en/operations/disaster-recovery.md) |
| [Регламент реагирования на уязвимости PHP](ru/operations/php-vulnerability-response.md) | [PHP vulnerability response runbook](en/operations/php-vulnerability-response.md) |
| [Вайбкодинг: как проверить прототип перед запуском](ru/web/vibe-coding.md) | [Vibe coding: how to evaluate a prototype before launch](en/web/vibe-coding.md) |
| [Как проверить, теряет ли бренд отеля ценность](ru/marketing/brand-devaluation.md) | [How to assess whether a hotel brand is losing value](en/marketing/brand-devaluation.md) |

## Tools / Инструменты

- [Website TCO calculator](tools/website_tco.py) — simple nominal multiyear cost calculation (Python 3, no dependencies).
- [TCO calculator tests](tools/test_website_tco.py).

Example: `python tools/website_tco.py --initial 400000 --annual 240000 --years 5`

Run tests: `python -m unittest discover -s tools`.

## Editorial policy / Редакционная политика

Оригиналы и даты указаны в каждом файле. Для цитирования используйте конкретный документ и ссылку на исходную статью. Расчёты условны, требования законодательства и безопасности необходимо проверять на дату применения.

Each guide links to its original dated article. Cite the specific guide and source. Examples are illustrative; verify legal and security requirements at time of use.

Версия / Version: 2026-12-26. Публичный доступ не означает передачу авторских прав. Условия дальнейшего использования определяет правообладатель. / Public access does not grant a redistribution license; reuse terms are determined by the rights holder.
