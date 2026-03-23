import { db, auth } from './firebase-config.js';
import { signInWithEmailAndPassword, onAuthStateChanged, signOut } from "https://www.gstatic.com/firebasejs/10.9.0/firebase-auth.js";
import { collection, getDocs, addDoc, updateDoc, deleteDoc, doc, orderBy, query } from "https://www.gstatic.com/firebasejs/10.9.0/firebase-firestore.js";

window.compressImage = function(file) {
  return new Promise((resolve, reject) => {
    const reader = new FileReader();
    reader.readAsDataURL(file);
    reader.onload = event => {
      const img = new Image();
      img.src = event.target.result;
      img.onload = () => {
        const canvas = document.createElement('canvas');
        let width = img.width;
        let height = img.height;
        const maxDim = 800;
        if (width > height) {
          if (width > maxDim) { height *= maxDim / width; width = maxDim; }
        } else {
          if (height > maxDim) { width *= maxDim / height; height = maxDim; }
        }
        canvas.width = width;
        canvas.height = height;
        const ctx = canvas.getContext('2d');
        ctx.drawImage(img, 0, 0, width, height);
        resolve(canvas.toDataURL('image/jpeg', 0.7));
      };
      img.onerror = error => reject(error);
    };
    reader.onerror = error => reject(error);
  });
};

const loginScreen = document.getElementById('login-screen');
const dashboardScreen = document.getElementById('dashboard-screen');
const loginForm = document.getElementById('login-form');
const loginError = document.getElementById('login-error');
const logoutBtn = document.getElementById('logout-btn');
const tabBtns = document.querySelectorAll('.tab-btn');
const tabContents = document.querySelectorAll('.tab-content');

const projectsList = document.getElementById('admin-projects-list');
const projectFormContainer = document.getElementById('project-form-container');
const projectForm = document.getElementById('project-form');
const showAddProjectBtn = document.getElementById('show-add-project');
const cancelProjectBtn = document.getElementById('cancel-project');
const projectFormTitle = document.getElementById('project-form-title');

const achievementsList = document.getElementById('admin-achievements-list');
const achievementFormContainer = document.getElementById('achievement-form-container');
const achievementForm = document.getElementById('achievement-form');
const showAddAchievementBtn = document.getElementById('show-add-achievement');
const cancelAchievementBtn = document.getElementById('cancel-achievement');
const achievementFormTitle = document.getElementById('achievement-form-title');

const certificationsList = document.getElementById('admin-certifications-list');
const certificationFormContainer = document.getElementById('certification-form-container');
const certificationForm = document.getElementById('certification-form');
const showAddCertificationBtn = document.getElementById('show-add-certification');
const cancelCertificationBtn = document.getElementById('cancel-certification');
const certificationFormTitle = document.getElementById('certification-form-title');

const skillsList = document.getElementById('admin-skills-list');
const skillFormContainer = document.getElementById('skill-form-container');
const skillForm = document.getElementById('skill-form');
const showAddSkillBtn = document.getElementById('show-add-skill');
const cancelSkillBtn = document.getElementById('cancel-skill');
const skillFormTitle = document.getElementById('skill-form-title');

onAuthStateChanged(auth, (user) => {
  if (user) {
    loginScreen.classList.add('hidden');
    dashboardScreen.classList.remove('hidden');
    loadAdminProjects();
    loadAdminAchievements();
    loadAdminCertifications();
    if(typeof loadAdminSkills === 'function') loadAdminSkills();
  } else {
    loginScreen.classList.remove('hidden');
    dashboardScreen.classList.add('hidden');
  }
});

loginForm.addEventListener('submit', async (e) => {
  e.preventDefault();
  const email = document.getElementById('email').value.trim();
  const password = document.getElementById('password').value;
  const loginBtn = document.getElementById('login-btn');
  const originalText = loginBtn.textContent;
  
  loginBtn.textContent = 'Authenticating...';
  loginBtn.disabled = true;
  loginError.textContent = '';

  try {
    await signInWithEmailAndPassword(auth, email, password);
  } catch (error) {
    console.error("Login Error:", error);
    loginError.textContent = "Error: " + error.message;
  } finally {
    loginBtn.textContent = originalText;
    loginBtn.disabled = false;
  }
});

logoutBtn.addEventListener('click', () => signOut(auth));

tabBtns.forEach(btn => {
  btn.addEventListener('click', () => {
    tabBtns.forEach(b => b.classList.remove('active'));
    tabContents.forEach(c => {
      c.classList.remove('active');
      c.classList.add('hidden');
    });
    btn.classList.add('active');
    const target = document.getElementById(btn.dataset.target);
    target.classList.add('active');
    target.classList.remove('hidden');
  });
});

// PROJECTS
showAddProjectBtn.addEventListener('click', () => {
  projectForm.reset();
  document.getElementById('project-id').value = '';
  document.getElementById('project-snapshot').value = '';
  document.getElementById('project-snapshot-url').value = '';
  document.getElementById('snapshot-preview').innerHTML = '';
  projectFormTitle.textContent = 'Add New Project';
  projectFormContainer.classList.remove('hidden');
});
cancelProjectBtn.addEventListener('click', () => projectFormContainer.classList.add('hidden'));

projectForm.addEventListener('submit', async (e) => {
  e.preventDefault();
  const id = document.getElementById('project-id').value;
  const submitBtn = document.getElementById('save-project-btn');
  const originalText = submitBtn.textContent;
  
  submitBtn.textContent = 'Saving...';
  submitBtn.disabled = true;

  try {
    let snapshotUrl = document.getElementById('project-snapshot-url').value;
    const snapshotFile = document.getElementById('project-snapshot').files[0];
    
    if (snapshotFile) {
      submitBtn.textContent = 'Compressing Image...';
      snapshotUrl = await window.compressImage(snapshotFile);
    }

    const projectData = {
      title: document.getElementById('project-title').value,
      subtitle: document.getElementById('project-subtitle').value,
      description: document.getElementById('project-desc').value,
      tech: document.getElementById('project-tech').value,
      link: document.getElementById('project-link').value,
      snapshot: snapshotUrl,
      createdAt: new Date().toISOString()
    };

    if (id) await updateDoc(doc(db, "projects", id), projectData);
    else await addDoc(collection(db, "projects"), projectData);
    
    projectFormContainer.classList.add('hidden');
    loadAdminProjects();
  } catch (error) { 
    alert("Failed to save: " + error.message); 
  } finally {
    submitBtn.textContent = originalText;
    submitBtn.disabled = false;
  }
});

async function loadAdminProjects() {
  projectsList.innerHTML = '<p>Loading projects...</p>';
  try {
    const q = query(collection(db, "projects"), orderBy("createdAt", "desc"));
    const snap = await getDocs(q);
    if (snap.empty) { projectsList.innerHTML = '<p>No projects found.</p>'; return; }
    let html = '';
    window.projectsData = {};
    snap.forEach((doc) => {
      const data = doc.data();
      window.projectsData[doc.id] = data;
      html += `
        <div class="admin-item-card">
          <div class="item-info">
            <h4>${data.title}</h4>
            <p>${data.subtitle} | ${data.tech}</p>
          </div>
          <div class="item-actions">
            <button class="btn btn-sm btn-ghost" onclick="editProject('${doc.id}')">Edit</button>
            <button class="btn btn-sm btn-danger" onclick="deleteProject('${doc.id}')">Delete</button>
          </div>
        </div>
      `;
    });
    projectsList.innerHTML = html;
  } catch (error) {}
}

window.editProject = (id) => {
  const data = window.projectsData[id];
  document.getElementById('project-id').value = id;
  document.getElementById('project-title').value = data.title;
  document.getElementById('project-subtitle').value = data.subtitle;
  document.getElementById('project-desc').value = data.description;
  document.getElementById('project-tech').value = data.tech;
  document.getElementById('project-link').value = data.link;

  document.getElementById('project-snapshot').value = '';
  document.getElementById('project-snapshot-url').value = data.snapshot || '';
  
  const preview = document.getElementById('snapshot-preview');
  if (data.snapshot) {
      preview.innerHTML = `<img src="${data.snapshot}" style="max-height: 80px; border-radius: 4px; border: 1px solid var(--border);">`;
  } else {
      preview.innerHTML = '';
  }

  projectFormTitle.textContent = 'Edit Project';
  projectFormContainer.classList.remove('hidden');
};

window.deleteProject = async (id) => {
  if (confirm("Delete this?")) {
    await deleteDoc(doc(db, "projects", id));
    loadAdminProjects();
  }
};

// ACHIEVEMENTS
if(showAddAchievementBtn) {
  showAddAchievementBtn.addEventListener('click', () => {
    achievementForm.reset();
    document.getElementById('achievement-id').value = '';
    document.getElementById('achievement-icon').value = '🏆';
    achievementFormTitle.textContent = 'Add Achievement';
    achievementFormContainer.classList.remove('hidden');
  });
  cancelAchievementBtn.addEventListener('click', () => achievementFormContainer.classList.add('hidden'));

  achievementForm.addEventListener('submit', async (e) => {
    e.preventDefault();
    const id = document.getElementById('achievement-id').value;
    const data = {
      title: document.getElementById('achievement-title').value,
      icon: document.getElementById('achievement-icon').value,
      description: document.getElementById('achievement-desc').value,
      createdAt: new Date().toISOString()
    };
    if (id) await updateDoc(doc(db, "achievements", id), data);
    else await addDoc(collection(db, "achievements"), data);
    achievementFormContainer.classList.add('hidden');
    loadAdminAchievements();
  });
}

async function loadAdminAchievements() {
  achievementsList.innerHTML = '<p>Loading...</p>';
  try {
    const q = query(collection(db, "achievements"), orderBy("createdAt", "desc"));
    const snap = await getDocs(q);
    if (snap.empty) { achievementsList.innerHTML = '<p>No achievements.</p>'; return; }
    let html = '';
    window.achievementsData = {};
    snap.forEach((doc) => {
      const data = doc.data();
      window.achievementsData[doc.id] = data;
      html += `
        <div class="admin-item-card">
          <div class="item-info"><h4>${data.icon} ${data.title}</h4><p>${data.description}</p></div>
          <div class="item-actions">
            <button class="btn btn-sm btn-ghost" onclick="editAchievement('${doc.id}')">Edit</button>
            <button class="btn btn-sm btn-danger" onclick="deleteAchievement('${doc.id}')">Delete</button>
          </div>
        </div>
      `;
    });
    achievementsList.innerHTML = html;
  } catch (error) {}
}

window.editAchievement = (id) => {
  const data = window.achievementsData[id];
  document.getElementById('achievement-id').value = id;
  document.getElementById('achievement-title').value = data.title;
  document.getElementById('achievement-icon').value = data.icon;
  document.getElementById('achievement-desc').value = data.description;
  achievementFormTitle.textContent = 'Edit Achievement';
  achievementFormContainer.classList.remove('hidden');
};

window.deleteAchievement = async (id) => {
  if (confirm("Delete this?")) {
    await deleteDoc(doc(db, "achievements", id));
    loadAdminAchievements();
  }
};

// CERTIFICATIONS
if(showAddCertificationBtn) {
  showAddCertificationBtn.addEventListener('click', () => {
    certificationForm.reset();
    document.getElementById('certification-id').value = '';
    certificationFormTitle.textContent = 'Add Certification';
    certificationFormContainer.classList.remove('hidden');
  });
  cancelCertificationBtn.addEventListener('click', () => certificationFormContainer.classList.add('hidden'));

  certificationForm.addEventListener('submit', async (e) => {
    e.preventDefault();
    const id = document.getElementById('certification-id').value;
    const data = {
      title: document.getElementById('certification-title').value,
      issuer: document.getElementById('certification-issuer').value,
      createdAt: new Date().toISOString()
    };
    if (id) await updateDoc(doc(db, "certifications", id), data);
    else await addDoc(collection(db, "certifications"), data);
    certificationFormContainer.classList.add('hidden');
    loadAdminCertifications();
  });
}

async function loadAdminCertifications() {
  if(!certificationsList) return;
  certificationsList.innerHTML = '<p>Loading...</p>';
  try {
    const q = query(collection(db, "certifications"), orderBy("createdAt", "desc"));
    const snap = await getDocs(q);
    if (snap.empty) { certificationsList.innerHTML = '<p>No certifications.</p>'; return; }
    let html = '';
    window.certificationsData = {};
    snap.forEach((doc) => {
      const data = doc.data();
      window.certificationsData[doc.id] = data;
      html += `
        <div class="admin-item-card">
          <div class="item-info"><h4>${data.title}</h4><p>${data.issuer}</p></div>
          <div class="item-actions">
            <button class="btn btn-sm btn-ghost" onclick="editCertification('${doc.id}')">Edit</button>
            <button class="btn btn-sm btn-danger" onclick="deleteCertification('${doc.id}')">Delete</button>
          </div>
        </div>
      `;
    });
    certificationsList.innerHTML = html;
  } catch (error) {}
}

window.editCertification = (id) => {
  const data = window.certificationsData[id];
  document.getElementById('certification-id').value = id;
  document.getElementById('certification-title').value = data.title;
  document.getElementById('certification-issuer').value = data.issuer;
  certificationFormTitle.textContent = 'Edit Certification';
  certificationFormContainer.classList.remove('hidden');
};

window.deleteCertification = async (id) => {
  if (confirm("Delete this?")) {
    await deleteDoc(doc(db, "certifications", id));
    loadAdminCertifications();
  }
};

// SKILLS
if(showAddSkillBtn) {
  showAddSkillBtn.addEventListener('click', () => {
    skillForm.reset();
    document.getElementById('skill-id').value = '';
    document.getElementById('skill-fullwidth').value = 'false';
    skillFormTitle.textContent = 'Add Skill Category';
    skillFormContainer.classList.remove('hidden');
  });
  cancelSkillBtn.addEventListener('click', () => skillFormContainer.classList.add('hidden'));

  skillForm.addEventListener('submit', async (e) => {
    e.preventDefault();
    const id = document.getElementById('skill-id').value;
    const data = {
      category: document.getElementById('skill-category').value,
      skills: document.getElementById('skill-items').value,
      fullWidth: document.getElementById('skill-fullwidth').value === 'true',
      createdAt: new Date().toISOString()
    };
    if (id) await updateDoc(doc(db, "skills", id), data);
    else await addDoc(collection(db, "skills"), data);
    skillFormContainer.classList.add('hidden');
    loadAdminSkills();
  });
}

async function loadAdminSkills() {
  if (!skillsList) return;
  skillsList.innerHTML = '<p>Loading skills...</p>';
  try {
    const q = query(collection(db, "skills"), orderBy("createdAt", "asc"));
    const snap = await getDocs(q);
    if (snap.empty) { skillsList.innerHTML = '<p>No skills.</p>'; return; }
    let html = '';
    window.skillsData = {};
    snap.forEach((doc) => {
      const data = doc.data();
      window.skillsData[doc.id] = data;
      html += `
        <div class="admin-item-card">
          <div class="item-info"><h4>${data.category}</h4><p>${data.skills}</p></div>
          <div class="item-actions">
            <button class="btn btn-sm btn-ghost" onclick="editSkill('${doc.id}')">Edit</button>
            <button class="btn btn-sm btn-danger" onclick="deleteSkill('${doc.id}')">Delete</button>
          </div>
        </div>
      `;
    });
    skillsList.innerHTML = html;
  } catch (error) {}
}

window.editSkill = (id) => {
  const data = window.skillsData[id];
  document.getElementById('skill-id').value = id;
  document.getElementById('skill-category').value = data.category;
  document.getElementById('skill-items').value = data.skills;
  document.getElementById('skill-fullwidth').value = data.fullWidth ? 'true' : 'false';
  skillFormTitle.textContent = 'Edit Skill Category';
  skillFormContainer.classList.remove('hidden');
};

window.deleteSkill = async (id) => {
  if (confirm("Delete this?")) {
    await deleteDoc(doc(db, "skills", id));
    loadAdminSkills();
  }
};
