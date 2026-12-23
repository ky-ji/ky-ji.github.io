{% if site.data.news.main and site.data.news.main.size > 0 %}
<h2 id="news" class="news-heading">News</h2>

<div class="news-feed">
  {% for item in site.data.news.main %}
  {% if item.featured %}
  <div class="news-item news-item--featured">
    <div class="news-date">
      <span>{{ item.date }}</span>
      {% if item.tag %}<span class="news-tag">{{ item.tag }}</span>{% endif %}
    </div>
    <div class="news-body">
      <div class="news-text">{{ item.text }}</div>
      {% if item.links %}
      <div class="news-links">
        {% for link in item.links %}
        <a href="{{ link.url }}" class="news-pill" target="_blank" rel="noopener">{{ link.label }}</a>
        {% endfor %}
      </div>
      {% endif %}
    </div>
  </div>
  {% else %}
  <div class="news-item">
    <div class="news-date">{{ item.date }}</div>
    <div class="news-body">
      <div class="news-text">{{ item.text }}</div>
    </div>
  </div>
  {% endif %}
  {% endfor %}
</div>
{% endif %}
