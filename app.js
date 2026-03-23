import { db } from './firebase-config.js';
import { collection, getDocs, orderBy, query } from "https://www.gstatic.com/firebasejs/10.9.0/firebase-firestore.js";

window.toggleReadMore = function(id) {
    const desc = document.getElementById(`desc-${id}`);
    const btn = document.getElementById(`btn-${id}`);
    if (desc.style.webkitLineClamp === '4') {
        desc.style.webkitLineClamp = 'unset';
        btn.textContent = 'Read Less';
    } else {
        desc.style.webkitLineClamp = '4';
        btn.textContent = 'Read More';
    }
}

window.openSnapshot = function(url) {
    const modal = document.getElementById('snapshot-modal');
    const modalImg = document.getElementById('modal-img');
    if (!modal || !modalImg) return;
    
    modalImg.src = url;
    modal.classList.add('active');
    document.body.style.overflow = 'hidden'; // Lock scroll
}

window.closeSnapshot = function() {
    const modal = document.getElementById('snapshot-modal');
    if (!modal) return;
    
    modal.classList.remove('active');
    document.body.style.overflow = ''; // Restore scroll
}

// Close on escape key
document.addEventListener('keydown', (e) => {
    if (e.key === 'Escape') window.closeSnapshot();
});

// Close when clicking backdrop
document.getElementById('snapshot-modal')?.addEventListener('click', (e) => {
    if (e.target.id === 'snapshot-modal') window.closeSnapshot();
});

async function loadProjects() {
  const projectsContainer = document.getElementById('projects-container');
  if (!projectsContainer) return;
  try {
    const q = query(collection(db, "projects"), orderBy("createdAt", "desc"));
    const querySnapshot = await getDocs(q);
    if (querySnapshot.empty) {
      projectsContainer.innerHTML = '<p style="color: var(--muted); padding: 2rem;">No projects added yet. Check back soon!</p>';
      return;
    }
    let html = '';
    querySnapshot.forEach((doc) => {
      const data = doc.data();
      const techSpans = data.tech ? data.tech.split(',').map(t => `<span>${t.trim()}</span>`).join('') : '';
      const snapshotBtn = data.snapshot ? `<button onclick="openSnapshot(\`${data.snapshot}\`)" class="project-link snapshot-btn" style="background:none; border:none; color: var(--neon3); margin-top: 0.5rem; cursor:pointer; padding:0;"><span style="font-size:1rem">📸</span> View Snapshot</button>` : '';
      html += `
        <div class="project-card">
          <div class="project-num">${data.subtitle || 'PROJECT'}</div>
          <h3 class="project-title">${data.title || 'Untitled'}</h3>
          
          <div class="project-desc-wrapper" style="flex-grow: 1;">
              <p class="project-desc clamp-text" id="desc-${doc.id}" style="display: -webkit-box; -webkit-line-clamp: 4; -webkit-box-orient: vertical; overflow: hidden; margin-bottom: 0.5rem;">${data.description || ''}</p>
              <button onclick="toggleReadMore('${doc.id}')" id="btn-${doc.id}" style="background: none; border: none; color: var(--neon2); cursor: pointer; font-family: var(--mono); font-size: 0.75rem; padding: 0;">Read More</button>
          </div>

          <div class="project-tech" style="margin-top: 1.5rem;">${techSpans}</div>
          <div style="margin-top: 0.5rem; display: flex; flex-direction: column; gap: 0.5rem; align-items: flex-start;">
            <a href="${data.link || '#'}" target="_blank" class="project-link">View Project →</a>
            ${snapshotBtn}
          </div>
        </div>
      `;
    });
    projectsContainer.innerHTML = html;
  } catch (error) {
    console.error("Error loading projects:", error);
    projectsContainer.innerHTML = '<p style="color: var(--neon3); padding: 2rem;">Error loading projects. Make sure Firebase is configured correctly.</p>';
  }
}

async function loadAchievements() {
    const achievementsContainer = document.getElementById('achievements-container');
    if (!achievementsContainer) return;
    try {
        const q = query(collection(db, "achievements"), orderBy("createdAt", "desc"));
        const querySnapshot = await getDocs(q);
        if (querySnapshot.empty) {
            achievementsContainer.innerHTML = '<p style="color: var(--muted); padding: 2rem;">No achievements added yet.</p>';
            return;
        }
        let html = '';
        querySnapshot.forEach((doc) => {
            const data = doc.data();
            html += `
            <div class="achievement-card">
                <div class="achievement-icon" style="background: rgba(124,111,255,0.1);">${data.icon || '🏆'}</div>
                <div>
                    <div class="achievement-title">${data.title}</div>
                    <div class="achievement-desc">${data.description}</div>
                </div>
            </div>
            `;
        });
        achievementsContainer.innerHTML = html;
    } catch (error) {
        console.error("Error loading achievements:", error);
        achievementsContainer.innerHTML = '<p style="color: var(--neon3); padding: 2rem;">Error loading achievements. Make sure Firebase is configured correctly.</p>';
    }
}

async function loadCertifications() {
    const certificationsContainer = document.getElementById('certifications-container');
    if (!certificationsContainer) return;
    try {
        const q = query(collection(db, "certifications"), orderBy("createdAt", "desc"));
        const querySnapshot = await getDocs(q);
        if (querySnapshot.empty) {
            certificationsContainer.innerHTML = '<p style="color: var(--muted); padding: 2rem;">No certifications added yet.</p>';
            return;
        }
        let html = '';
        querySnapshot.forEach((doc) => {
            const data = doc.data();
            html += `
            <div class="cert-item"><div class="cert-dot"></div><div style="flex:1"><div class="cert-name">${data.title}</div></div><div class="cert-issuer">${data.issuer}</div></div>
            `;
        });
        certificationsContainer.innerHTML = html;
    } catch (error) {
        console.error("Error loading certifications:", error);
        certificationsContainer.innerHTML = '<p style="color: var(--neon3); padding: 2rem;">Error loading certifications. Make sure Firebase is configured correctly.</p>';
    }
}

async function loadSkills() {
    const skillsContainer = document.getElementById('skills-container');
    if (!skillsContainer) return;

    try {
        const q = query(collection(db, "skills"), orderBy("createdAt", "asc"));
        const querySnapshot = await getDocs(q);
        
        if (querySnapshot.empty) {
            skillsContainer.innerHTML = '<p style="color: var(--muted); padding: 2rem;">No skills added yet.</p>';
            return;
        }

        let html = '';
        querySnapshot.forEach((doc) => {
            const data = doc.data();
            const pills = data.skills ? data.skills.split(',').map(s => `<span class="skill-pill">${s.trim()}</span>`).join('') : '';
            const wideStyle = data.fullWidth === true || data.fullWidth === 'true' ? 'style="grid-column: 1 / -1;"' : '';
            
            html += `
            <div class="skill-category" ${wideStyle}>
                <div class="skill-cat-title">${data.category}</div>
                <div class="skill-pills">${pills}</div>
            </div>
            `;
        });
        skillsContainer.innerHTML = html;
    } catch (error) {
        console.error("Error loading skills:", error);
    }
}

document.addEventListener('DOMContentLoaded', () => {
  loadProjects();
  loadAchievements();
  loadCertifications();
  loadSkills();
});
