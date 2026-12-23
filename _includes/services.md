<h2 id="services" class="section-heading">Services</h2>

<div class="services-list">
  {% if site.data.services.reviewer and site.data.services.reviewer.size > 0 %}
  <div class="service-item">
    <div class="service-role">Reviewer</div>
    <div class="service-body">
      <div class="service-chips">
        {% for venue in site.data.services.reviewer %}
        <span class="service-chip">{{ venue }}</span>
        {% endfor %}
      </div>
    </div>
  </div>
  {% endif %}
  {% if site.data.services.teaching and site.data.services.teaching.size > 0 %}
  <div class="service-item">
    <div class="service-role">TA</div>
    <div class="service-body">
      {% for item in site.data.services.teaching %}
      <div class="service-course-row">
        <div class="service-course-main">
          <span class="service-course">{{ item.course }}</span>{% if item.code %}<span class="service-code">{{ item.code }}</span>{% endif %}
        </div>
        {% if item.term %}<span class="service-term">{{ item.term }}</span>{% endif %}
      </div>
      {% endfor %}
    </div>
  </div>
  {% endif %}
</div>
