import axios from 'axios';

export async function generateReport(formData) {
  try {
    const response = await axios.post('/api/generate', formData, {
      responseType: 'blob'
    });

    // Trigger download
    const url = window.URL.createObjectURL(response.data);
    const link = document.createElement('a');
    link.href = url;
    link.download = `ЗВІТ-ЛР${formData.lab_number}-КМ-${formData.student_name}.docx`;
    document.body.appendChild(link);
    link.click();
    document.body.removeChild(link);
    window.URL.revokeObjectURL(url);

    return { success: true };
  } catch (error) {
    console.error('Error generating report:', error);
    return {
      success: false,
      error: error.response?.data?.detail || error.message
    };
  }
}
