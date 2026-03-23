import { initializeApp } from "https://www.gstatic.com/firebasejs/10.9.0/firebase-app.js";
import { getFirestore } from "https://www.gstatic.com/firebasejs/10.9.0/firebase-firestore.js";
import { getAuth } from "https://www.gstatic.com/firebasejs/10.9.0/firebase-auth.js";
import { getStorage } from "https://www.gstatic.com/firebasejs/10.9.0/firebase-storage.js";

// TODO: Replace the following with your app's Firebase project configuration
// You can find this in your Firebase Console -> Project Settings -> General -> Your apps
const firebaseConfig = {
  apiKey: "AIzaSyAN-7jx3TBXEJxaa0Xt2jdIWcHFsZNxr0M",
  authDomain: "athul-portfolio-ad4c3.firebaseapp.com",
  projectId: "athul-portfolio-ad4c3",
  storageBucket: "athul-portfolio-ad4c3.firebasestorage.app",
  messagingSenderId: "33417046159",
  appId: "1:33417046159:web:0f5aa4d679223a346368fa",
  measurementId: "G-R21BNL346G"
};

// Initialize Firebase
const app = initializeApp(firebaseConfig);
const db = getFirestore(app);
const auth = getAuth(app);
const storage = getStorage(app);

export { db, auth, storage };
