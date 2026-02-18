import { BrowserRouter, Routes, Route, Navigate } from "react-router-dom";
import Home from "./pages/Home";
import CreateJD from "./pages/CreateJD";
import UploadResume from "./pages/UploadResume";
import JDMatches from "./pages/JDMatches";
import Navbar from "./components/Navbar";
import CandidateMatches from "./pages/CandidateMatches";
import Register from "./pages/Register";

const PrivateRoute = ({ children }) => {
  const token = localStorage.getItem("token");
  return token ? children : <Navigate to="/" />;
};

function App() {
  return (
    <BrowserRouter>
      <Routes>
        <Route path="/" element={<Home />} />

        <Route
          path="/create-jd"
          element={
            <PrivateRoute>
              <Navbar />
              <CreateJD />
            </PrivateRoute>
          }
        />

        <Route
          path="/upload-resume"
          element={
            <PrivateRoute>
              <Navbar />
              <UploadResume />
            </PrivateRoute>
          }
        />

        <Route
          path="/matches"
          element={
            <PrivateRoute>
              <Navbar />
              <JDMatches />
            </PrivateRoute>
          }
        />
        <Route
            path="/matches/:jd_id"
            element={<CandidateMatches />
        }
        />
        <Route path="/register" element={<Register />} />
      </Routes>
    </BrowserRouter>
  );
}

export default App;
