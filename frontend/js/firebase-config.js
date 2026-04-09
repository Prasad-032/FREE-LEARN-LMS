// ============================================================
//  Firebase Configuration - FreeLearn LMS
//  Replace the values below with your Firebase project config
//  Get it from: Firebase Console → Project Settings → Your Apps → Web
// ============================================================

import { initializeApp } from "https://www.gstatic.com/firebasejs/10.12.0/firebase-app.js";
import {
  getAuth,
  createUserWithEmailAndPassword,
  signInWithEmailAndPassword,
  sendPasswordResetEmail,
  updateProfile,
  signOut,
  onAuthStateChanged
} from "https://www.gstatic.com/firebasejs/10.12.0/firebase-auth.js";

// For Firebase JS SDK v7.20.0 and later, measurementId is optional
const firebaseConfig = {
  apiKey: "AIzaSyDsjFlSFSs8cvhZPcAqQYkHy95IpgcqIf8",
  authDomain: "freelearn-lms.firebaseapp.com",
  projectId: "freelearn-lms",
  storageBucket: "freelearn-lms.firebasestorage.app",
  messagingSenderId: "70047938266",
  appId: "1:70047938266:web:80a05f529fca262c30d7e3",
  measurementId: "G-04BLS52KNV"
};

const app  = initializeApp(firebaseConfig);
const auth = getAuth(app);

export {
  auth,
  createUserWithEmailAndPassword,
  signInWithEmailAndPassword,
  sendPasswordResetEmail,
  updateProfile,
  signOut,
  onAuthStateChanged
};
