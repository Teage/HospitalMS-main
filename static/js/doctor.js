 // Set today's date in date fields
        document.addEventListener('DOMContentLoaded', function() {
            const today = new Date().toISOString().split('T')[0];
            document.getElementById('visit-date').value = today;
            document.getElementById('rx-date').value = today;
        });

        // Navigation function
        function showSection(sectionId) {
            // Hide all sections
            const sections = document.querySelectorAll('.content-section');
            sections.forEach(section => {
                section.classList.remove('active');
            });

            // Remove active class from all nav links
            const navLinks = document.querySelectorAll('.nav-link');
            navLinks.forEach(link => {
                link.classList.remove('active');
            });

            // Show selected section
            document.getElementById(sectionId).classList.add('active');

            // Add active class to clicked link
            event.target.classList.add('active');
        }

        // Medical Record Functions
        function saveMedicalRecord(event) {
            event.preventDefault();
            
            const record = {
                patientId: document.getElementById('patient-id').value,
                visitDate: document.getElementById('visit-date').value,
                bloodPressure: document.getElementById('blood-pressure').value,
                temperature: document.getElementById('temperature').value,
                heartRate: document.getElementById('heart-rate').value,
                weight: document.getElementById('weight').value,
                symptoms: document.getElementById('symptoms').value,
                diagnosis: document.getElementById('diagnosis').value,
                treatment: document.getElementById('treatment').value,
                notes: document.getElementById('notes').value
            };

            console.log('Medical Record Saved:', record);
            showSuccessMessage('Medical record saved successfully!', 'success-msg');
            document.getElementById('medical-record-form').reset();
            
            // Add to table
            addMedicalRecordToTable(record);
        }

        function addMedicalRecordToTable(record) {
            const tbody = document.getElementById('medical-records-table');
            const row = document.createElement('tr');
            row.innerHTML = `
                <td>${record.patientId}</td>
                <td>${record.visitDate}</td>
                <td>${record.diagnosis}</td>
                <td>${record.bloodPressure}</td>
                <td>${record.temperature}°C</td>
                <td>
                    <button class="btn-edit" onclick="viewRecord('${record.patientId}')">View</button>
                    <button class="btn-delete" onclick="deleteRecord('${record.patientId}')">Delete</button>
                </td>
            `;
            tbody.insertBefore(row, tbody.firstChild);
        }

        // Prescription Functions
        function savePrescription(event) {
            event.preventDefault();
            
            const prescription = {
                patientId: document.getElementById('rx-patient-id').value,
                medicationName: document.getElementById('medication-name').value,
                dosage: document.getElementById('dosage').value,
                frequency: document.getElementById('frequency').value,
                duration: document.getElementById('duration').value,
                instructions: document.getElementById('instructions').value,
                date: document.getElementById('rx-date').value
            };

            console.log('Prescription Saved:', prescription);
            showSuccessMessage('Prescription saved successfully!', 'rx-success-msg');
            document.getElementById('prescription-form').reset();
            
            // Add to table
            addPrescriptionToTable(prescription);
        }

        function addPrescriptionToTable(prescription) {
            const tbody = document.getElementById('prescriptions-table');
            const rxId = 'RX' + Math.floor(Math.random() * 10000);
            const row = document.createElement('tr');
            row.innerHTML = `
                <td>${rxId}</td>
                <td>${prescription.patientId}</td>
                <td>${prescription.medicationName}</td>
                <td>${prescription.dosage}</td>
                <td>${prescription.frequency}</td>
                <td>${prescription.date}</td>
                <td>
                    <button class="btn-edit" onclick="editPrescription('${rxId}')">Edit</button>
                    <button class="btn-delete" onclick="deletePrescription('${rxId}')">Delete</button>
                </td>
            `;
            tbody.insertBefore(row, tbody.firstChild);
        }

        // Utility Functions
        function showSuccessMessage(message, elementId) {
            const msgElement = document.getElementById(elementId);
            msgElement.textContent = message;
            msgElement.style.display = 'block';
            setTimeout(() => {
                msgElement.style.display = 'none';
            }, 3000);
        }

        function editPatient(patientId) {
            alert('Edit patient: ' + patientId);
        }

        function deletePatient(patientId) {
            if (confirm('Are you sure you want to delete this patient?')) {
                alert('Patient deleted: ' + patientId);
            }
        }

        function editAppointment(appointmentId) {
            alert('Edit appointment: ' + appointmentId);
        }

        function deleteAppointment(appointmentId) {
            if (confirm('Are you sure you want to cancel this appointment?')) {
                alert('Appointment cancelled: ' + appointmentId);
            }
        }

        function viewRecord(patientId) {
            alert('View medical record for patient: ' + patientId);
        }

        function deleteRecord(patientId) {
            if (confirm('Are you sure you want to delete this record?')) {
                alert('Record deleted: ' + patientId);
            }
        }

        function editPrescription(rxId) {
            alert('Edit prescription: ' + rxId);
        }

        function deletePrescription(rxId) {
            if (confirm('Are you sure you want to delete this prescription?')) {
                alert('Prescription deleted: ' + rxId);
            }
        }

        function logout() {
            if (confirm('Are you sure you want to logout?')) {
                alert('Logging out...');
                // Redirect to login page
                // window.location.href = '/login';
            }
        }