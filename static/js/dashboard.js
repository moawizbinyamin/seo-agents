// SEO Agent Dashboard JavaScript

let currentAnalysisId = null;
let activityChart = null;
let typeChart = null;

// Initialize dashboard
document.addEventListener('DOMContentLoaded', function() {
    loadDashboardData();
    setupEventListeners();
    initializeCharts();
    setupSidebarToggle();
});

// Load Chart.js if not already loaded
function loadChartJS() {
    return new Promise((resolve, reject) => {
        if (typeof Chart !== 'undefined') {
            resolve();
            return;
        }
        
        const script = document.createElement('script');
        script.src = 'https://cdn.jsdelivr.net/npm/chart.js@4.4.0/dist/chart.min.js';
        script.onload = () => {
            console.log('Chart.js loaded successfully');
            resolve();
        };
        script.onerror = () => {
            console.error('Failed to load Chart.js');
            reject();
        };
        document.head.appendChild(script);
    });
}

// Setup sidebar toggle for mobile
function setupSidebarToggle() {
    // Close sidebar when clicking outside on mobile
    document.addEventListener('click', function(e) {
        if (window.innerWidth <= 768) {
            const sidebar = document.querySelector('.sidebar');
            const toggle = document.querySelector('.sidebar-toggle');
            
            if (!sidebar.contains(e.target) && !toggle.contains(e.target)) {
                sidebar.classList.remove('show');
            }
        }
    });
}

// Toggle sidebar on mobile
function toggleSidebar() {
    const sidebar = document.querySelector('.sidebar');
    sidebar.classList.toggle('show');
}

// Setup event listeners
function setupEventListeners() {
    // Groq Research Form
    document.getElementById('groq-form').addEventListener('submit', function(e) {
        e.preventDefault();
        const query = document.getElementById('groq-query').value.trim();
        if (query) {
            runGroqResearch(query);
        }
    });

    // GSC Query Form
    document.getElementById('gsc-query-form').addEventListener('submit', function(e) {
        e.preventDefault();
        const keyword = document.getElementById('gsc-keyword').value.trim();
        if (keyword) {
            runGSCAnalysis('query', keyword);
        }
    });

    // GSC Page Form
    document.getElementById('gsc-page-form').addEventListener('submit', function(e) {
        e.preventDefault();
        const page = document.getElementById('gsc-page').value.trim();
        if (page) {
            runGSCAnalysis('page', '', page);
        }
    });

    // GA4 Form
    document.getElementById('ga4-form').addEventListener('submit', function(e) {
        e.preventDefault();
        const page = document.getElementById('ga4-page').value.trim();
        runGA4Analysis(page);
    });
}

// Navigation functions
function showDashboard() {
    hideAllContent();
    document.getElementById('dashboard-content').style.display = 'block';
    document.getElementById('page-title').textContent = 'Dashboard';
    updateActiveNav('dashboard');
    loadDashboardData();
    closeSidebarOnMobile();
}

function showGroqResearch() {
    hideAllContent();
    document.getElementById('groq-content').style.display = 'block';
    document.getElementById('page-title').textContent = 'AI Research';
    updateActiveNav('groq');
    closeSidebarOnMobile();
}

function showGSCAnalysis() {
    hideAllContent();
    document.getElementById('gsc-content').style.display = 'block';
    document.getElementById('page-title').textContent = 'GSC Analysis';
    updateActiveNav('gsc');
    closeSidebarOnMobile();
}

function showGA4Analysis() {
    hideAllContent();
    document.getElementById('ga4-content').style.display = 'block';
    document.getElementById('page-title').textContent = 'GA4 Analysis';
    updateActiveNav('ga4');
    closeSidebarOnMobile();
}

function showHistory() {
    hideAllContent();
    document.getElementById('history-content').style.display = 'block';
    document.getElementById('page-title').textContent = 'Analysis History';
    updateActiveNav('history');
    loadHistory();
    closeSidebarOnMobile();
}

function closeSidebarOnMobile() {
    if (window.innerWidth <= 768) {
        const sidebar = document.querySelector('.sidebar');
        sidebar.classList.remove('show');
    }
}

function hideAllContent() {
    const contents = ['dashboard-content', 'groq-content', 'gsc-content', 'ga4-content', 'history-content'];
    contents.forEach(id => {
        document.getElementById(id).style.display = 'none';
    });
}

function updateActiveNav(activeId) {
    const navLinks = document.querySelectorAll('.nav-link');
    navLinks.forEach(link => link.classList.remove('active'));
    
    const activeLink = document.querySelector(`[onclick="show${activeId.charAt(0).toUpperCase() + activeId.slice(1)}()"]`);
    if (activeLink) {
        activeLink.classList.add('active');
    }
}

// API Functions
async function runGroqResearch(query) {
    showLoading();
    try {
        const response = await fetch('/api/groq-research', {
            method: 'POST',
            headers: {
                'Content-Type': 'application/json',
            },
            body: JSON.stringify({ query: query })
        });
        
        const result = await response.json();
        hideLoading();
        
        if (result.status === 'success') {
            displayGroqResults(result.data);
            refreshStats();
        } else {
            showError('Groq Research Error', result.message);
        }
    } catch (error) {
        hideLoading();
        showError('Network Error', 'Failed to connect to the server');
    }
}

async function runGSCAnalysis(mode, query = '', page = '') {
    showLoading();
    try {
        const response = await fetch('/api/gsc-analysis', {
            method: 'POST',
            headers: {
                'Content-Type': 'application/json',
            },
            body: JSON.stringify({ 
                mode: mode,
                query: query,
                page: page
            })
        });
        
        const result = await response.json();
        hideLoading();
        
        if (result.status === 'success') {
            displayGSCResults(result.data);
            refreshStats();
        } else {
            showError('GSC Analysis Error', result.message);
        }
    } catch (error) {
        hideLoading();
        showError('Network Error', 'Failed to connect to the server');
    }
}

async function runGA4Analysis(page = '') {
    showLoading();
    try {
        const response = await fetch('/api/ga4-analysis', {
            method: 'POST',
            headers: {
                'Content-Type': 'application/json',
            },
            body: JSON.stringify({ page: page })
        });
        
        const result = await response.json();
        hideLoading();
        
        if (result.status === 'success') {
            displayGA4Results(result.data);
            refreshStats();
        } else {
            showError('GA4 Analysis Error', result.message);
        }
    } catch (error) {
        hideLoading();
        showError('Network Error', 'Failed to connect to the server');
    }
}

// Display Results Functions
function displayGroqResults(data) {
    const resultsDiv = document.getElementById('groq-results');
    const outputDiv = document.getElementById('groq-output');
    
    outputDiv.innerHTML = `<pre class="fade-in">${data}</pre>`;
    resultsDiv.style.display = 'block';
    
    // Scroll to results
    resultsDiv.scrollIntoView({ behavior: 'smooth' });
}

function displayGSCResults(data) {
    const resultsDiv = document.getElementById('gsc-results');
    const outputDiv = document.getElementById('gsc-output');
    
    if (data.type === 'structured' && data.pages) {
        // Display structured data with charts
        let html = '<div class="fade-in">';
        
        if (data.pages.length > 0) {
            html += '<h6>Page Performance</h6>';
            html += '<div class="table-responsive">';
            html += '<table class="table table-striped table-sm">';
            html += '<thead><tr><th>URL</th><th>Clicks</th><th>Impressions</th><th>CTR</th><th>Position</th></tr></thead>';
            html += '<tbody>';
            
            data.pages.forEach(page => {
                html += `<tr>
                    <td><small>${page.url}</small></td>
                    <td><span class="badge bg-primary">${page.clicks}</span></td>
                    <td><span class="badge bg-info">${page.impressions}</span></td>
                    <td><span class="badge bg-success">${page.ctr.toFixed(1)}%</span></td>
                    <td><span class="badge bg-warning">${page.position.toFixed(1)}</span></td>
                </tr>`;
            });
            
            html += '</tbody></table></div>';
        }
        
        html += '</div>';
        outputDiv.innerHTML = html;
    } else {
        // Display raw output
        outputDiv.innerHTML = `<pre class="fade-in">${data.raw_output || data}</pre>`;
    }
    
    resultsDiv.style.display = 'block';
    resultsDiv.scrollIntoView({ behavior: 'smooth' });
}

function displayGA4Results(data) {
    const resultsDiv = document.getElementById('ga4-results');
    const outputDiv = document.getElementById('ga4-output');
    
    if (data.type === 'structured' && data.metrics) {
        let html = '<div class="fade-in">';
        html += '<h6>GA4 Metrics</h6>';
        html += '<div class="alert alert-info">';
        html += `<strong>Summary:</strong> ${data.metrics.summary || 'Analysis completed'}`;
        html += '</div>';
        html += '</div>';
        outputDiv.innerHTML = html;
    } else {
        outputDiv.innerHTML = `<pre class="fade-in">${data.raw_output || data}</pre>`;
    }
    
    resultsDiv.style.display = 'block';
    resultsDiv.scrollIntoView({ behavior: 'smooth' });
}

// Dashboard Functions
async function loadDashboardData() {
    try {
        const response = await fetch('/api/stats');
        const stats = await response.json();
        
        // Update stats cards
        document.getElementById('total-analyses').textContent = stats.total_analyses;
        document.getElementById('groq-count').textContent = stats.groq_count;
        document.getElementById('gsc-count').textContent = stats.gsc_count;
        document.getElementById('ga4-count').textContent = stats.ga4_count;
        
        // Update recent activity table
        updateRecentActivity(stats.recent_analyses);
        
        // Update charts
        updateCharts(stats);
        
    } catch (error) {
        console.error('Failed to load dashboard data:', error);
    }
}

function updateRecentActivity(analyses) {
    const tbody = document.getElementById('recent-tbody');
    tbody.innerHTML = '';
    
    analyses.forEach(analysis => {
        const row = document.createElement('tr');
        row.innerHTML = `
            <td><span class="analysis-icon ${analysis.type}"><i class="fas fa-${getAnalysisIcon(analysis.type)}"></i></span>${analysis.type.toUpperCase()}</td>
            <td><small>${analysis.query}</small></td>
            <td><small>${formatDate(analysis.created_at)}</small></td>
            <td><button class="btn btn-sm btn-outline-primary" onclick="viewAnalysis('${analysis.type}', '${analysis.query}')">View</button></td>
        `;
        tbody.appendChild(row);
    });
}

function updateCharts(stats) {
    // Check if Chart.js is loaded
    if (typeof Chart === 'undefined') {
        console.error('Chart.js is not loaded');
        // Try to load Chart.js
        loadChartJS().then(() => {
            updateCharts(stats);
        });
        return;
    }
    
    // Activity Chart (placeholder - would need real time-series data)
    if (activityChart) {
        activityChart.destroy();
    }
    
    const activityCtx = document.getElementById('activityChart').getContext('2d');
    activityChart = new Chart(activityCtx, {
        type: 'line',
        data: {
            labels: ['Mon', 'Tue', 'Wed', 'Thu', 'Fri', 'Sat', 'Sun'],
            datasets: [{
                label: 'Analyses',
                data: [12, 19, 3, 5, 2, 3, 7], // Placeholder data
                borderColor: '#667eea',
                backgroundColor: 'rgba(102, 126, 234, 0.1)',
                tension: 0.4
            }]
        },
        options: {
            responsive: true,
            maintainAspectRatio: false,
            plugins: {
                legend: {
                    display: false
                }
            },
            scales: {
                y: {
                    beginAtZero: true
                }
            }
        }
    });
    
    // Type Chart
    if (typeChart) {
        typeChart.destroy();
    }
    
    const typeCtx = document.getElementById('typeChart').getContext('2d');
    typeChart = new Chart(typeCtx, {
        type: 'doughnut',
        data: {
            labels: ['AI Research', 'GSC Analysis', 'GA4 Analysis'],
            datasets: [{
                data: [stats.groq_count, stats.gsc_count, stats.ga4_count],
                backgroundColor: ['#667eea', '#17a2b8', '#ffc107'],
                borderWidth: 2,
                borderColor: '#fff'
            }]
        },
        options: {
            responsive: true,
            maintainAspectRatio: false,
            plugins: {
                legend: {
                    position: 'bottom'
                }
            }
        }
    });
}

// History Functions
async function loadHistory() {
    try {
        const response = await fetch('/api/history');
        const history = await response.json();
        
        const tbody = document.getElementById('history-tbody');
        tbody.innerHTML = '';
        
        history.forEach(item => {
            const row = document.createElement('tr');
            row.innerHTML = `
                <td><span class="analysis-icon ${item.type}"><i class="fas fa-${getAnalysisIcon(item.type)}"></i></span>${item.type.toUpperCase()}</td>
                <td><small>${item.query}</small></td>
                <td><span class="badge bg-${getStatusColor(item.status)}">${item.status}</span></td>
                <td><small>${formatDate(item.created_at)}</small></td>
                <td>
                    <button class="btn btn-sm btn-outline-primary me-1" onclick="viewAnalysis('${item.type}', '${item.query}')">View</button>
                    <button class="btn btn-sm btn-outline-secondary" onclick="exportAnalysis(${item.id})">Export</button>
                </td>
            `;
            tbody.appendChild(row);
        });
        
    } catch (error) {
        console.error('Failed to load history:', error);
    }
}

// Export Functions
async function exportAnalysis(analysisId) {
    try {
        const response = await fetch(`/api/export/${analysisId}`);
        const result = await response.json();
        
        if (result.data) {
            downloadFile(result.data, result.filename, result.type);
        } else {
            showError('Export Error', result.error);
        }
    } catch (error) {
        showError('Export Error', 'Failed to export analysis');
    }
}

function downloadFile(data, filename, type) {
    const blob = new Blob([data], { type: type === 'csv' ? 'text/csv' : 'text/plain' });
    const url = window.URL.createObjectURL(blob);
    const a = document.createElement('a');
    a.href = url;
    a.download = filename;
    document.body.appendChild(a);
    a.click();
    document.body.removeChild(a);
    window.URL.revokeObjectURL(url);
}

// Utility Functions
function showLoading() {
    const modal = new bootstrap.Modal(document.getElementById('loadingModal'));
    modal.show();
}

function hideLoading() {
    const modal = bootstrap.Modal.getInstance(document.getElementById('loadingModal'));
    if (modal) {
        modal.hide();
    }
}

function showError(title, message) {
    alert(`${title}: ${message}`);
}

function refreshData() {
    if (document.getElementById('dashboard-content').style.display !== 'none') {
        loadDashboardData();
    }
}

function refreshStats() {
    loadDashboardData();
}

function getAnalysisIcon(type) {
    const icons = {
        'groq': 'brain',
        'gsc': 'search',
        'ga4': 'chart-bar'
    };
    return icons[type] || 'question';
}

function getStatusColor(status) {
    const colors = {
        'completed': 'success',
        'running': 'warning',
        'failed': 'danger'
    };
    return colors[status] || 'secondary';
}

function formatDate(dateString) {
    const date = new Date(dateString);
    return date.toLocaleDateString() + ' ' + date.toLocaleTimeString();
}

function viewAnalysis(type, query) {
    // Switch to appropriate tab and show results
    switch(type) {
        case 'groq':
            showGroqResearch();
            document.getElementById('groq-query').value = query;
            break;
        case 'gsc':
            showGSCAnalysis();
            document.getElementById('gsc-keyword').value = query;
            break;
        case 'ga4':
            showGA4Analysis();
            document.getElementById('ga4-page').value = query;
            break;
    }
}

function exportResults(type) {
    // This would export the current results
    console.log(`Exporting ${type} results`);
}

function showProfile() {
    alert('Profile management coming soon!');
}

function showSettings() {
    alert('Settings panel coming soon!');
}

// Initialize charts
function initializeCharts() {
    // Charts will be initialized when dashboard data is loaded
}

// Auto-refresh dashboard every 5 minutes
setInterval(() => {
    if (document.getElementById('dashboard-content').style.display !== 'none') {
        loadDashboardData();
    }
}, 300000);
