{% if site.data.awards.main and site.data.awards.main.size > 0 %}
<h2 id="selected-awards" class="section-heading">Selected Awards</h2>

<div class="awards-list">
  {% for award in site.data.awards.main %}
  <div class="award-item">
    <div class="award-date">{{ award.date }}</div>
    <div class="award-body">
      <div class="award-main">
        <span class="award-title">{{ award.title }}</span>{% if award.org %}<span class="award-sep" aria-hidden="true">&middot;</span><span class="award-org">{{ award.org }}</span>{% endif %}
      </div>
      {% if award.badge %}
      <span class="award-badge">{{ award.badge }}</span>
      {% endif %}
    </div>
  </div>
  {% endfor %}
</div>
{% endif %}
