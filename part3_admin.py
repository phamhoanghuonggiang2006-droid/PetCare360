# -*- coding: utf-8 -*-
ADMIN_HTML = """
    <!-- ======================================================== -->
    <!-- VIEW 2: GIAO DIỆN QUẢN TRỊ VIÊN CHUYÊN NGHIỆP (ADMIN VIEW) -->
    <!-- ======================================================== -->
    <div x-show="currentRole === 'admin'" class="min-h-screen flex flex-col bg-slate-50 text-slate-800 font-sans" x-transition:enter="transition ease-out duration-200" x-transition:enter-start="opacity-0 scale-98" x-transition:enter-end="opacity-100 scale-100">
        
        <!-- TOP BAR ADMIN (SaaS Header) -->
        <header class="sticky top-0 z-40 bg-white border-b border-slate-200 h-16 flex items-center justify-between px-4 lg:px-6 shadow-sm">
            <div class="flex items-center gap-3 md:gap-5">
                <button @click="sidebarOpen = !sidebarOpen" class="p-2 rounded-xl hover:bg-slate-100 text-slate-600 transition" title="Mở/Đóng menu">
                    <i class="fa-solid fa-bars text-base"></i>
                </button>
                <div class="flex items-center gap-2.5">
                    <div class="w-9 h-9 rounded-xl bg-gradient-to-tr from-sky-600 to-teal-500 flex items-center justify-center text-white font-black text-lg shadow-sm shadow-sky-500/20">
                        <i class="fa-solid fa-shield-cat text-lg"></i>
                    </div>
                    <div>
                        <div class="flex items-center gap-1.5">
                            <span class="font-black text-slate-900 text-base tracking-tight leading-none">PetCare<span class="text-sky-600">360</span></span>
                            <span class="text-[10px] bg-sky-100 text-sky-800 font-extrabold px-2 py-0.5 rounded-full uppercase tracking-wider">Admin</span>
                        </div>
                        <span class="text-[10px] text-slate-400 font-medium">Hệ thống quản trị & điều hành</span>
                    </div>
                </div>

                <!-- Global Branch Select -->
                <div class="relative hidden md:block">
                    <div class="inline-flex items-center gap-1.5 px-3 py-1.5 bg-sky-50 border border-sky-200/80 rounded-xl text-xs font-bold text-sky-900 shadow-2xs select-none">
                        <span>📍 Cơ sở Chính: Quận 1, TP.HCM</span>
                    </div>
                </div>
            </div>

            <!-- Header Right Actions -->
            <div class="flex items-center gap-3">
                <!-- Nút chuyển sang giao diện Khách Hàng (Customer View) -->
                <button @click="switchToCustomer()" class="px-3 py-1.5 rounded-xl bg-slate-100 hover:bg-slate-200 text-slate-700 text-xs font-bold transition flex items-center gap-1.5 border border-slate-200 shadow-2xs">
                    <i class="fa-solid fa-store text-sky-600"></i>
                    <span class="hidden sm:inline">Về Shop Khách Hàng</span>
                </button>

                <!-- Nút thông báo / Việc cần xử lý -->
                <button @click="switchAdminTab('dashboard')" class="relative p-2 rounded-xl bg-amber-50 hover:bg-amber-100 text-amber-700 border border-amber-200 text-xs font-bold transition flex items-center gap-1.5">
                    <i class="fa-solid fa-bell text-amber-600"></i>
                    <span class="hidden md:inline">Cần xử lý</span>
                    <span class="w-5 h-5 bg-rose-500 text-white rounded-full text-[10px] font-black flex items-center justify-center">3</span>
                </button>

                <div class="h-6 w-px bg-slate-200 mx-1"></div>

                <!-- Admin Profile Card -->
                <div class="flex items-center gap-2.5">
                    <div class="w-9 h-9 rounded-full bg-gradient-to-tr from-sky-600 to-indigo-600 text-white flex items-center justify-center font-black text-xs shadow-sm">
                        HL
                    </div>
                    <div class="hidden lg:block text-left">
                        <div class="text-xs font-bold text-slate-800 leading-tight">Hoàng Long</div>
                        <div class="text-[10px] text-sky-600 font-semibold">Quản Trị Viên Cấp Cao</div>
                    </div>
                    <button @click="logout()" class="text-xs bg-rose-50 text-rose-600 border border-rose-200 p-2 lg:px-2.5 lg:py-1.5 rounded-xl font-bold hover:bg-rose-100 transition flex items-center gap-1.5" title="Đăng xuất">
                        <i class="fa-solid fa-power-off text-xs"></i>
                        <span class="hidden xl:inline">Thoát</span>
                    </button>
                </div>
            </div>
        </header>

        <!-- MAIN LAYOUT: SIDEBAR + CONTENT -->
        <div class="flex-1 flex overflow-hidden">
            
            <!-- SIDEBAR ADMIN CHUYÊN NGHIỆP -->
            <aside x-show="sidebarOpen" class="w-64 bg-white border-r border-slate-200 flex flex-col shrink-0 transition-all duration-200 select-none">
                <div class="p-3 space-y-1 overflow-y-auto flex-1">
                    
                    <div class="px-3 pt-2 pb-1 text-[11px] font-bold text-slate-400 uppercase tracking-wider">Báo cáo & Giám sát</div>
                    
                    <!-- 1. DASHBOARD BÁO CÁO -->
                    <button @click="switchAdminTab('dashboard')" :class="activeAdminTab === 'dashboard' ? 'bg-sky-50 text-sky-700 font-bold border-r-4 border-sky-600 shadow-2xs' : 'text-slate-600 hover:bg-slate-50 font-medium'" class="w-full flex items-center gap-3 px-3 py-2.5 rounded-xl text-xs transition text-left">
                        <i class="fa-solid fa-chart-line text-sm w-4 text-center text-sky-600"></i>
                        <span class="flex-1">Dashboard Tổng Quan</span>
                    </button>

                    <div class="px-3 pt-3 pb-1 text-[11px] font-bold text-slate-400 uppercase tracking-wider">Kinh Doanh & Dịch Vụ</div>

                    <!-- 2. QUẢN LÝ ĐƠN HÀNG -->
                    <button @click="switchAdminTab('orders')" :class="activeAdminTab === 'orders' ? 'bg-sky-50 text-sky-700 font-bold border-r-4 border-sky-600 shadow-2xs' : 'text-slate-600 hover:bg-slate-50 font-medium'" class="w-full flex items-center justify-between px-3 py-2.5 rounded-xl text-xs transition text-left">
                        <div class="flex items-center gap-3">
                            <i class="fa-solid fa-bag-shopping text-sm w-4 text-center text-blue-600"></i>
                            <span>Quản lý Đơn hàng</span>
                        </div>
                        <span class="bg-blue-100 text-blue-800 text-[10px] font-bold px-1.5 py-0.5 rounded-full" x-text="adminRecentOrders.length"></span>
                    </button>

                    <!-- 3. QUẢN LÝ DỊCH VỤ -->
                    <button @click="switchAdminTab('services')" :class="activeAdminTab === 'services' ? 'bg-sky-50 text-sky-700 font-bold border-r-4 border-sky-600 shadow-2xs' : 'text-slate-600 hover:bg-slate-50 font-medium'" class="w-full flex items-center justify-between px-3 py-2.5 rounded-xl text-xs transition text-left">
                        <div class="flex items-center gap-3">
                            <i class="fa-solid fa-scissors text-sm w-4 text-center text-teal-600"></i>
                            <span>Quản lý Dịch vụ</span>
                        </div>
                        <span class="bg-teal-100 text-teal-800 text-[10px] font-bold px-1.5 py-0.5 rounded-full" x-text="adminServicesList.length"></span>
                    </button>

                    <!-- 4. QUẢN LÝ TỒN KHO -->
                    <button @click="switchAdminTab('inventory')" :class="activeAdminTab === 'inventory' ? 'bg-sky-50 text-sky-700 font-bold border-r-4 border-sky-600 shadow-2xs' : 'text-slate-600 hover:bg-slate-50 font-medium'" class="w-full flex items-center justify-between px-3 py-2.5 rounded-xl text-xs transition text-left">
                        <div class="flex items-center gap-3">
                            <i class="fa-solid fa-boxes-stacked text-sm w-4 text-center text-amber-600"></i>
                            <span>Quản lý Tồn Kho</span>
                        </div>
                        <span class="bg-amber-100 text-amber-800 text-[10px] font-bold px-1.5 py-0.5 rounded-full" x-text="inventoryItems.length"></span>
                    </button>

                    <!-- 5. QUẢN LÝ HOTEL -->
                    <button @click="switchAdminTab('hotel')" :class="activeAdminTab === 'hotel' ? 'bg-sky-50 text-sky-700 font-bold border-r-4 border-sky-600 shadow-2xs' : 'text-slate-600 hover:bg-slate-50 font-medium'" class="w-full flex items-center justify-between px-3 py-2.5 rounded-xl text-xs transition text-left">
                        <div class="flex items-center gap-3">
                            <i class="fa-solid fa-hotel text-sm w-4 text-center text-indigo-600"></i>
                            <span>Quản lý Hotel</span>
                        </div>
                        <span class="bg-indigo-100 text-indigo-800 text-[10px] font-bold px-1.5 py-0.5 rounded-full">40 Phòng</span>
                    </button>

                    <!-- 9. FLOW PETSHIP (ĐIỀU PHỐI VẬN CHUYỂN) -->
                    <button @click="switchAdminTab('petship')" :class="activeAdminTab === 'petship' ? 'bg-sky-50 text-sky-700 font-bold border-r-4 border-sky-600 shadow-2xs' : 'text-slate-600 hover:bg-slate-50 font-medium'" class="w-full flex items-center justify-between px-3 py-2.5 rounded-xl text-xs transition text-left">
                        <div class="flex items-center gap-3">
                            <i class="fa-solid fa-truck-fast text-sm w-4 text-center text-emerald-600"></i>
                            <span>Điều phối PetShip</span>
                        </div>
                        <span class="bg-emerald-100 text-emerald-800 text-[10px] font-bold px-1.5 py-0.5 rounded-full">Live</span>
                    </button>

                    <div class="px-3 pt-3 pb-1 text-[11px] font-bold text-slate-400 uppercase tracking-wider">Vận Hành & Khách Hàng</div>

                    <!-- 6. QUẢN LÝ NHÂN SỰ -->
                    <button @click="switchAdminTab('staff')" :class="activeAdminTab === 'staff' ? 'bg-sky-50 text-sky-700 font-bold border-r-4 border-sky-600 shadow-2xs' : 'text-slate-600 hover:bg-slate-50 font-medium'" class="w-full flex items-center justify-between px-3 py-2.5 rounded-xl text-xs transition text-left">
                        <div class="flex items-center gap-3">
                            <i class="fa-solid fa-id-badge text-sm w-4 text-center text-purple-600"></i>
                            <span>Quản lý Nhân sự</span>
                        </div>
                        <span class="bg-purple-100 text-purple-800 text-[10px] font-bold px-1.5 py-0.5 rounded-full" x-text="staffList.length"></span>
                    </button>

                    <!-- 7. QUẢN LÝ KHÁCH HÀNG -->
                    <button @click="switchAdminTab('customers')" :class="activeAdminTab === 'customers' ? 'bg-sky-50 text-sky-700 font-bold border-r-4 border-sky-600 shadow-2xs' : 'text-slate-600 hover:bg-slate-50 font-medium'" class="w-full flex items-center justify-between px-3 py-2.5 rounded-xl text-xs transition text-left">
                        <div class="flex items-center gap-3">
                            <i class="fa-solid fa-users text-sm w-4 text-center text-sky-600"></i>
                            <span>Quản lý Khách hàng</span>
                        </div>
                        <span class="bg-sky-100 text-sky-800 text-[10px] font-bold px-1.5 py-0.5 rounded-full" x-text="adminCustomersList.length"></span>
                    </button>

                    <!-- 8. HỒ SƠ THÚ CƯNG -->
                    <button @click="switchAdminTab('pets')" :class="activeAdminTab === 'pets' ? 'bg-sky-50 text-sky-700 font-bold border-r-4 border-sky-600 shadow-2xs' : 'text-slate-600 hover:bg-slate-50 font-medium'" class="w-full flex items-center justify-between px-3 py-2.5 rounded-xl text-xs transition text-left">
                        <div class="flex items-center gap-3">
                            <i class="fa-solid fa-paw text-sm w-4 text-center text-rose-600"></i>
                            <span>Hồ sơ Thú cưng</span>
                        </div>
                        <span class="bg-rose-100 text-rose-800 text-[10px] font-bold px-1.5 py-0.5 rounded-full" x-text="adminPetProfilesList.length"></span>
                    </button>

                </div>

                <!-- Footer Sidebar -->
                <div class="p-3 border-t border-slate-100 bg-slate-50 text-center">
                    <div class="text-[11px] font-bold text-slate-600">PetCare360 Enterprise v4.2</div>
                    <div class="text-[10px] text-slate-400">Đồng bộ Cloud Realtime 24/7</div>
                </div>
            </aside>

            <!-- MAIN WORKSPACE CONTAINER (Desktop-first 1440px) -->
            <main class="flex-1 overflow-y-auto bg-slate-50/80 p-4 md:p-6 lg:p-8">
                <div class="max-w-[1440px] mx-auto space-y-6">

                    <!-- ======================================================== -->
                    <!-- MODULE 1: DASHBOARD BÁO CÁO, PHÂN TÍCH DOANH THU & WEB -->
                    <!-- ======================================================== -->
                    <section x-show="activeAdminTab === 'dashboard'" class="space-y-6 animate-fadeIn">
                        
                        <!-- Header & Filters (Mục 2) -->
                        <div class="flex flex-col lg:flex-row lg:items-center justify-between gap-4 bg-white p-5 rounded-2xl border border-slate-200/80 shadow-xs">
                            <div>
                                <h1 class="text-xl md:text-2xl font-black text-slate-900 tracking-tight flex items-center gap-2.5">
                                    <i class="fa-solid fa-chart-pie text-sky-600"></i>
                                    <span>Báo cáo & Phân tích tổng quan</span>
                                </h1>
                                <p class="text-xs text-slate-500 mt-1">
                                    Theo dõi các chỉ số doanh thu kinh doanh, lưu lượng truy cập website và hiệu quả bán hàng đa kênh PetCare360.
                                </p>
                            </div>

                            <!-- Bộ lọc thời gian nhanh & Nút hành động -->
                            <div class="flex flex-wrap items-center gap-2.5">
                                <!-- ButtonGroup Thời gian -->
                                <div class="inline-flex rounded-xl p-1 bg-slate-100 border border-slate-200 text-xs font-semibold">
                                    <button @click="applyAdminDashboardTimeFilter('today')" :class="adminDashboardTimeFilter === 'today' ? 'bg-sky-600 text-white font-bold shadow-xs' : 'text-slate-600 hover:text-slate-900'" class="px-2.5 py-1.5 rounded-lg transition">Hôm nay</button>
                                    <button @click="applyAdminDashboardTimeFilter('yesterday')" :class="adminDashboardTimeFilter === 'yesterday' ? 'bg-sky-600 text-white font-bold shadow-xs' : 'text-slate-600 hover:text-slate-900'" class="px-2.5 py-1.5 rounded-lg transition">Hôm qua</button>
                                    <button @click="applyAdminDashboardTimeFilter('7days')" :class="adminDashboardTimeFilter === '7days' ? 'bg-sky-600 text-white font-bold shadow-xs' : 'text-slate-600 hover:text-slate-900'" class="px-2.5 py-1.5 rounded-lg transition">7 ngày qua</button>
                                    <button @click="applyAdminDashboardTimeFilter('this_month')" :class="adminDashboardTimeFilter === 'this_month' ? 'bg-sky-600 text-white font-bold shadow-xs' : 'text-slate-600 hover:text-slate-900'" class="px-2.5 py-1.5 rounded-lg transition">Tháng này</button>
                                    <button @click="applyAdminDashboardTimeFilter('custom')" :class="adminDashboardTimeFilter === 'custom' ? 'bg-sky-600 text-white font-bold shadow-xs' : 'text-slate-600 hover:text-slate-900'" class="px-2.5 py-1.5 rounded-lg transition">Tùy chỉnh ngày</button>
                                </div>

                                <!-- Action buttons -->
                                <button @click="exportAdminReport()" class="px-3 py-2 rounded-xl border border-slate-300 hover:bg-slate-50 text-slate-700 font-bold text-xs transition flex items-center gap-1.5 shadow-2xs">
                                    <i class="fa-solid fa-file-arrow-down text-slate-500"></i>
                                    <span>Xuất báo cáo Excel/PDF</span>
                                </button>
                                <button @click="refreshAdminData()" class="px-3.5 py-2 rounded-xl bg-sky-600 hover:bg-sky-700 text-white font-bold text-xs transition flex items-center gap-1.5 shadow-sm shadow-sky-500/20">
                                    <i class="fa-solid fa-arrows-rotate"></i>
                                    <span>Làm mới dữ liệu</span>
                                </button>
                            </div>
                        </div>

                        <!-- 4 Thẻ Chỉ Số Nhanh (Metric Summary Cards - Mục 3) -->
                        <div class="grid grid-cols-1 sm:grid-cols-2 xl:grid-cols-4 gap-4">
                            <!-- Card 1: Tổng doanh thu -->
                            <div class="bg-white p-5 rounded-2xl border border-slate-200/80 shadow-xs hover:shadow-md transition">
                                <div class="flex items-center justify-between mb-3">
                                    <span class="text-xs font-bold text-slate-500 uppercase tracking-wider">Tổng doanh thu</span>
                                    <div class="w-10 h-10 rounded-xl bg-sky-50 text-sky-600 flex items-center justify-center text-base">
                                        <i class="fa-solid fa-sack-dollar"></i>
                                    </div>
                                </div>
                                <div class="text-2xl font-black text-slate-900 tracking-tight" x-text="adminRevenueMetrics.totalRevenueFormatted"></div>
                                <div class="flex items-center gap-1.5 mt-2.5">
                                    <span class="inline-flex items-center gap-1 text-xs font-bold text-emerald-600 bg-emerald-50 px-2 py-0.5 rounded-md">
                                        <i class="fa-solid fa-arrow-trend-up"></i>
                                        <span x-text="adminRevenueMetrics.growthRevenue"></span>
                                    </span>
                                    <span class="text-[11px] text-slate-400">so với kỳ trước</span>
                                </div>
                            </div>

                            <!-- Card 2: Tổng số đơn hàng -->
                            <div class="bg-white p-5 rounded-2xl border border-slate-200/80 shadow-xs hover:shadow-md transition">
                                <div class="flex items-center justify-between mb-3">
                                    <span class="text-xs font-bold text-slate-500 uppercase tracking-wider">Tổng số đơn hàng</span>
                                    <div class="w-10 h-10 rounded-xl bg-blue-50 text-blue-600 flex items-center justify-center text-base">
                                        <i class="fa-solid fa-cart-shopping"></i>
                                    </div>
                                </div>
                                <div class="text-2xl font-black text-slate-900 tracking-tight" x-text="adminRevenueMetrics.totalOrders + ' đơn'"></div>
                                <div class="flex items-center justify-between text-[11px] text-slate-500 mt-2.5">
                                    <span class="inline-flex items-center gap-1 text-xs font-bold text-emerald-600 bg-emerald-50 px-2 py-0.5 rounded-md">
                                        <i class="fa-solid fa-arrow-trend-up"></i>
                                        <span x-text="adminRevenueMetrics.growthOrders"></span>
                                    </span>
                                    <span class="font-medium">Xong: <strong class="text-slate-800" x-text="adminRevenueMetrics.completedOrders"></strong> | Đang làm: <strong class="text-amber-600" x-text="adminRevenueMetrics.processingOrders"></strong></span>
                                </div>
                            </div>

                            <!-- Card 3: Giá trị trung bình mỗi đơn (AOV) -->
                            <div class="bg-white p-5 rounded-2xl border border-slate-200/80 shadow-xs hover:shadow-md transition">
                                <div class="flex items-center justify-between mb-3">
                                    <span class="text-xs font-bold text-slate-500 uppercase tracking-wider">Giá trị TB mỗi đơn (AOV)</span>
                                    <div class="w-10 h-10 rounded-xl bg-indigo-50 text-indigo-600 flex items-center justify-center text-base">
                                        <i class="fa-solid fa-receipt"></i>
                                    </div>
                                </div>
                                <div class="text-2xl font-black text-slate-900 tracking-tight" x-text="adminRevenueMetrics.aovFormatted"></div>
                                <div class="flex items-center gap-1.5 mt-2.5">
                                    <span class="inline-flex items-center gap-1 text-xs font-bold text-emerald-600 bg-emerald-50 px-2 py-0.5 rounded-md">
                                        <i class="fa-solid fa-arrow-trend-up"></i>
                                        <span x-text="adminRevenueMetrics.growthAov"></span>
                                    </span>
                                    <span class="text-[11px] text-slate-400">so với kỳ trước</span>
                                </div>
                            </div>

                            <!-- Card 4: Lượng truy cập website -->
                            <div class="bg-white p-5 rounded-2xl border border-slate-200/80 shadow-xs hover:shadow-md transition">
                                <div class="flex items-center justify-between mb-3">
                                    <span class="text-xs font-bold text-slate-500 uppercase tracking-wider">Lượng truy cập website</span>
                                    <div class="w-10 h-10 rounded-xl bg-amber-50 text-amber-600 flex items-center justify-center text-base">
                                        <i class="fa-solid fa-globe"></i>
                                    </div>
                                </div>
                                <div class="text-2xl font-black text-slate-900 tracking-tight" x-text="adminRevenueMetrics.websiteTraffic.pageviews"></div>
                                <div class="flex items-center justify-between text-[11px] text-slate-500 mt-2.5">
                                    <span class="inline-flex items-center gap-1 text-xs font-bold text-emerald-600 bg-emerald-50 px-2 py-0.5 rounded-md">
                                        <i class="fa-solid fa-arrow-trend-up"></i>
                                        <span x-text="adminRevenueMetrics.growthTraffic"></span>
                                    </span>
                                    <span class="font-medium"><strong class="text-slate-800" x-text="adminRevenueMetrics.websiteTraffic.visitors"></strong> người truy cập</span>
                                </div>
                            </div>
                        </div>

                        <!-- Khu vực Biểu đồ Phân tích Doanh thu (Revenue Analytics Chart - Mục 4) -->
                        <div class="bg-white p-5 rounded-2xl border border-slate-200/80 shadow-xs space-y-4">
                            <div class="flex flex-col sm:flex-row sm:items-center justify-between gap-3 border-b border-slate-100 pb-3">
                                <div>
                                    <h3 class="text-base font-bold text-slate-900 flex items-center gap-2">
                                        <i class="fa-solid fa-chart-column text-sky-600"></i>
                                        <span>Xu Hướng Tăng Trưởng Doanh Thu & Đơn Hàng</span>
                                    </h3>
                                    <p class="text-xs text-slate-400">Biểu đồ đường biểu diễn dữ liệu thời gian thực theo từng mốc chu kỳ.</p>
                                </div>

                                <!-- Bộ lọc nhỏ góc trên biểu đồ: Doanh thu / Lợi nhuận / Số lượng đơn hàng -->
                                <div class="inline-flex rounded-xl p-1 bg-slate-100 border border-slate-200 text-xs font-bold">
                                    <button @click="setDashboardChartMetric('revenue')" :class="dashboardChartMetric === 'revenue' ? 'bg-sky-600 text-white shadow-2xs' : 'text-slate-600 hover:text-slate-900'" class="px-3 py-1.5 rounded-lg transition">Doanh thu</button>
                                    <button @click="setDashboardChartMetric('profit')" :class="dashboardChartMetric === 'profit' ? 'bg-sky-600 text-white shadow-2xs' : 'text-slate-600 hover:text-slate-900'" class="px-3 py-1.5 rounded-lg transition">Lợi nhuận</button>
                                    <button @click="setDashboardChartMetric('orders')" :class="dashboardChartMetric === 'orders' ? 'bg-sky-600 text-white shadow-2xs' : 'text-slate-600 hover:text-slate-900'" class="px-3 py-1.5 rounded-lg transition">Số lượng đơn hàng</button>
                                </div>
                            </div>

                            <!-- Canvas Chart.js -->
                            <div class="relative w-full h-80 pt-2">
                                <canvas id="adminRevenueMainChart" class="w-full h-full"></canvas>
                            </div>
                        </div>

                        <!-- Thống kê Hiệu suất Website (Traffic & Conversion - Mục 5) -->
                        <div class="grid grid-cols-1 lg:grid-cols-2 gap-6">
                            
                            <!-- Thẻ 1: Nguồn lưu lượng Traffic -->
                            <div class="bg-white p-5 rounded-2xl border border-slate-200/80 shadow-xs space-y-4">
                                <div class="flex items-center justify-between border-b border-slate-100 pb-3">
                                    <h3 class="text-sm font-bold text-slate-900 flex items-center gap-2">
                                        <i class="fa-solid fa-chart-pie text-teal-600"></i>
                                        <span>Nguồn Lưu Lượng Truy Cập Website</span>
                                    </h3>
                                    <span class="text-xs text-slate-400">100% Tổng lượng</span>
                                </div>

                                <div class="space-y-3.5 pt-1">
                                    <template x-for="item in adminTrafficSources" :key="item.source">
                                        <div>
                                            <div class="flex justify-between items-center text-xs mb-1">
                                                <span class="font-bold text-slate-700 flex items-center gap-2">
                                                    <span class="w-2.5 h-2.5 rounded-full" :class="item.colorClass"></span>
                                                    <span x-text="item.source"></span>
                                                </span>
                                                <span class="font-black text-slate-900" x-text="item.percent + '%'"></span>
                                            </div>
                                            <div class="w-full h-2.5 bg-slate-100 rounded-full overflow-hidden">
                                                <div class="h-full rounded-full transition-all duration-500" :class="item.colorClass" :style="'width: ' + item.percent + '%'"></div>
                                            </div>
                                        </div>
                                    </template>
                                </div>
                            </div>

                            <!-- Thẻ 2: Phễu Tỷ Lệ Chuyển Đổi (Conversion Funnel) -->
                            <div class="bg-white p-5 rounded-2xl border border-slate-200/80 shadow-xs space-y-4">
                                <div class="flex items-center justify-between border-b border-slate-100 pb-3">
                                    <h3 class="text-sm font-bold text-slate-900 flex items-center gap-2">
                                        <i class="fa-solid fa-filter text-indigo-600"></i>
                                        <span>Phễu Tỷ Lệ Chuyển Đổi (Conversion Rate)</span>
                                    </h3>
                                    <span class="text-xs font-bold text-emerald-600 bg-emerald-50 px-2 py-0.5 rounded-md">CR Trung bình 3.36%</span>
                                </div>

                                <div class="space-y-3 pt-1">
                                    <template x-for="(stage, idx) in adminConversionFunnel" :key="stage.step">
                                        <div class="p-3 rounded-xl bg-slate-50 border border-slate-100 flex items-center justify-between">
                                            <div class="flex items-center gap-3">
                                                <div class="w-7 h-7 rounded-lg bg-sky-100 text-sky-800 font-black text-xs flex items-center justify-center" x-text="idx + 1"></div>
                                                <div>
                                                    <div class="text-xs font-bold text-slate-800" x-text="stage.step"></div>
                                                    <div class="text-[11px] text-slate-400" x-text="stage.count + ' lượt'"></div>
                                                </div>
                                            </div>
                                            <div class="text-right">
                                                <div class="text-xs font-black text-sky-700" x-text="stage.percent + '%'"></div>
                                                <div class="w-24 h-1.5 bg-slate-200 rounded-full mt-1 overflow-hidden">
                                                    <div class="h-full bg-sky-600 rounded-full" :style="'width: ' + stage.percent + '%'"></div>
                                                </div>
                                            </div>
                                        </div>
                                    </template>
                                </div>
                            </div>
                        </div>

                        <!-- Bảng Dữ Liệu Chi Tiết Bổ Sung (Split View Data Tables - Mục 6) -->
                        <div class="grid grid-cols-1 lg:grid-cols-2 gap-6">
                            
                            <!-- Bảng 1: Top Sản Phẩm Bán Chạy -->
                            <div class="bg-white rounded-2xl border border-slate-200/80 shadow-xs overflow-hidden">
                                <div class="p-4 border-b border-slate-100 flex items-center justify-between">
                                    <h3 class="text-sm font-bold text-slate-900 flex items-center gap-2">
                                        <i class="fa-solid fa-trophy text-amber-500"></i>
                                        <span>Top Sản Phẩm Bán Chạy</span>
                                    </h3>
                                    <button @click="switchAdminTab('inventory')" class="text-xs font-bold text-sky-600 hover:text-sky-700">Xem tất cả</button>
                                </div>
                                <div class="overflow-x-auto">
                                    <table class="w-full text-left text-xs">
                                        <thead class="bg-slate-50/70 text-slate-500 border-b border-slate-100 uppercase tracking-wider font-bold">
                                            <tr>
                                                <th class="py-2.5 px-3">Sản phẩm</th>
                                                <th class="py-2.5 px-3 text-center">Đã bán</th>
                                                <th class="py-2.5 px-3 text-right">Tổng doanh thu</th>
                                            </tr>
                                        </thead>
                                        <tbody class="divide-y divide-slate-100 font-medium text-slate-700">
                                            <template x-for="p in adminTopProducts" :key="p.sku">
                                                <tr class="hover:bg-slate-50/80 transition">
                                                    <td class="py-3 px-3 flex items-center gap-2.5">
                                                        <img :src="p.image" class="w-9 h-9 rounded-lg object-cover border border-slate-200 shrink-0">
                                                        <div>
                                                            <div class="font-bold text-slate-900 leading-tight" x-text="p.name"></div>
                                                            <div class="text-[10px] text-slate-400 font-mono" x-text="p.sku"></div>
                                                        </div>
                                                    </td>
                                                    <td class="py-3 px-3 text-center font-bold text-slate-800" x-text="p.sold + ' cái'"></td>
                                                    <td class="py-3 px-3 text-right font-black text-sky-700" x-text="formatCurrency(p.revenue)"></td>
                                                </tr>
                                            </template>
                                        </tbody>
                                    </table>
                                </div>
                            </div>

                            <!-- Bảng 2: Đơn Hàng Mới Nhất Cần Xử Lý -->
                            <div class="bg-white rounded-2xl border border-slate-200/80 shadow-xs overflow-hidden">
                                <div class="p-4 border-b border-slate-100 flex items-center justify-between">
                                    <h3 class="text-sm font-bold text-slate-900 flex items-center gap-2">
                                        <i class="fa-solid fa-clock text-blue-600"></i>
                                        <span>Đơn Hàng Mới Nhất Cần Xử Lý</span>
                                    </h3>
                                    <button @click="switchAdminTab('orders')" class="text-xs font-bold text-sky-600 hover:text-sky-700">Xem tất cả</button>
                                </div>
                                <div class="overflow-x-auto">
                                    <table class="w-full text-left text-xs">
                                        <thead class="bg-slate-50/70 text-slate-500 border-b border-slate-100 uppercase tracking-wider font-bold">
                                            <tr>
                                                <th class="py-2.5 px-3">Mã đơn</th>
                                                <th class="py-2.5 px-3">Khách hàng</th>
                                                <th class="py-2.5 px-3 text-right">Tổng tiền</th>
                                                <th class="py-2.5 px-3 text-center">Trạng thái</th>
                                                <th class="py-2.5 px-3 text-center">Hành động</th>
                                            </tr>
                                        </thead>
                                        <tbody class="divide-y divide-slate-100 font-medium text-slate-700">
                                            <template x-for="order in adminRecentOrders" :key="order.orderId">
                                                <tr class="hover:bg-slate-50/80 transition">
                                                    <td class="py-3 px-3 font-mono font-bold text-sky-700" x-text="order.orderId"></td>
                                                    <td class="py-3 px-3">
                                                        <div class="font-bold text-slate-900" x-text="order.customerName"></div>
                                                        <div class="text-[10px] text-slate-400" x-text="order.customerPhone"></div>
                                                    </td>
                                                    <td class="py-3 px-3 text-right font-black text-slate-900" x-text="formatCurrency(order.total)"></td>
                                                    <td class="py-3 px-3 text-center">
                                                        <span :class="getOrderStatusBadgeClass(order.status)" class="px-2 py-0.5 rounded-full text-[10px] font-bold" x-text="getOrderStatusLabel(order.status)"></span>
                                                    </td>
                                                    <td class="py-3 px-3 text-center">
                                                        <button @click="openAdminOrderDetail(order)" class="px-2.5 py-1 bg-sky-50 hover:bg-sky-100 text-sky-700 border border-sky-200 rounded-lg text-xs font-bold transition">
                                                            Chi tiết
                                                        </button>
                                                    </td>
                                                </tr>
                                            </template>
                                        </tbody>
                                    </table>
                                </div>
                            </div>
                        </div>

                    </section>

                    <!-- ======================================================== -->
                    <!-- MODULE 2: QUẢN LÝ ĐƠN HÀNG (ORDER MANAGEMENT) -->
                    <!-- ======================================================== -->
                    <section x-show="activeAdminTab === 'orders'" class="space-y-4 animate-fadeIn">
                        
                        <!-- Header & Search Toolbar -->
                        <div class="flex flex-col sm:flex-row sm:items-center justify-between gap-3 bg-white p-4 rounded-2xl border border-slate-200/80 shadow-xs">
                            <div>
                                <h2 class="text-xl font-black text-slate-900 flex items-center gap-2">
                                    <i class="fa-solid fa-bag-shopping text-sky-600"></i>
                                    <span>Quản lý đơn hàng</span>
                                </h2>
                                <p class="text-xs text-slate-500">Tra cứu, cập nhật trạng thái và xuất hóa đơn bán hàng PetCare360.</p>
                            </div>

                            <div class="flex flex-wrap items-center gap-2">
                                <div class="relative w-56">
                                    <input type="text" x-model="adminOrderSearchQuery" placeholder="Tìm mã đơn, khách, SĐT..." class="w-full bg-slate-50 border border-slate-200 rounded-xl pl-8 pr-3 py-1.5 text-xs focus:outline-none focus:border-sky-500 font-medium">
                                    <i class="fa-solid fa-magnifying-glass absolute left-2.5 top-1/2 -translate-y-1/2 text-slate-400 text-xs"></i>
                                </div>

                                <!-- DROPDOWN BỘ LỌC ĐƠN HÀNG (TRẠNG THÁI & KHOẢNG THỜI GIAN) -->
                                <div class="relative" @click.outside="showOrderFilterDropdown = false">
                                    <button type="button" @click="showOrderFilterDropdown = !showOrderFilterDropdown" class="px-3 py-1.5 bg-slate-100 hover:bg-slate-200 text-slate-700 rounded-xl text-xs font-bold border border-slate-200 transition flex items-center gap-1.5 cursor-pointer">
                                        <i class="fa-solid fa-filter text-xs text-sky-600"></i>
                                        <span>Bộ lọc</span>
                                        <i class="fa-solid fa-chevron-down text-[10px] ml-0.5"></i>
                                    </button>
                                    <div x-show="showOrderFilterDropdown" x-cloak class="absolute right-0 top-full mt-2 w-64 bg-white rounded-2xl shadow-xl border border-slate-200 p-4 z-30 space-y-3 animate-fadeIn text-xs">
                                        <div>
                                            <label class="font-black text-slate-800 block mb-1.5 uppercase text-[10px] tracking-wider">Trạng thái đơn hàng:</label>
                                            <div class="space-y-1.5 max-h-36 overflow-y-auto pr-1 font-medium">
                                                <template x-for="st in ['ALL', 'Chờ xác nhận', 'Đang xử lý', 'Đang giao', 'Hoàn thành', 'Đã hủy']" :key="st">
                                                    <label class="flex items-center gap-2 cursor-pointer text-slate-700 hover:text-sky-600">
                                                        <input type="radio" name="orderStatusFilter" :value="st" x-model="adminOrderStatusFilter" class="text-sky-600 focus:ring-0">
                                                        <span x-text="st === 'ALL' ? 'Tất cả trạng thái' : st"></span>
                                                    </label>
                                                </template>
                                            </div>
                                        </div>
                                        <div class="pt-2 border-t border-slate-100">
                                            <label class="font-black text-slate-800 block mb-1.5 uppercase text-[10px] tracking-wider">Khoảng thời gian:</label>
                                            <select x-model="adminOrderTimeRangeFilter" class="w-full bg-slate-50 border border-slate-200 rounded-xl px-2.5 py-1.5 text-xs font-semibold text-slate-700">
                                                <option value="ALL">Tất cả thời gian</option>
                                                <option value="TODAY">Hôm nay</option>
                                                <option value="7DAYS">7 ngày qua</option>
                                                <option value="MONTH">Tháng này</option>
                                            </select>
                                        </div>
                                        <div class="pt-2 border-t border-slate-100 flex justify-between items-center">
                                            <button type="button" @click="adminOrderStatusFilter = 'ALL'; adminOrderTimeRangeFilter = 'ALL'; adminOrderSearchQuery = '';" class="text-[11px] text-slate-500 hover:underline">Đặt lại</button>
                                            <button type="button" @click="showOrderFilterDropdown = false" class="px-2.5 py-1 bg-sky-600 text-white rounded-lg font-bold text-[11px]">Áp dụng</button>
                                        </div>
                                    </div>
                                </div>

                                <!-- NÚT XUẤT CSV -->
                                <button type="button" @click="exportOrdersToCSV()" class="px-3 py-1.5 bg-sky-600 hover:bg-sky-700 text-white rounded-xl text-xs font-bold shadow-xs transition flex items-center gap-1.5 cursor-pointer">
                                    <i class="fa-solid fa-file-csv text-xs"></i>
                                    <span>Xuất dữ liệu (.CSV)</span>
                                </button>
                            </div>
                        </div>

                        <!-- Data Table 7 Cột Chuẩn Yêu Cầu -->
                        <div class="bg-white rounded-2xl border border-slate-200/80 shadow-xs overflow-hidden">
                            <div class="overflow-x-auto">
                                <table class="w-full text-left text-xs">
                                    <thead class="bg-slate-50 text-slate-500 border-b border-slate-200 uppercase tracking-wider font-bold">
                                        <tr>
                                            <th class="py-3 px-4">Mã đơn hàng</th>
                                            <th class="py-3 px-4">Thời gian đặt</th>
                                            <th class="py-3 px-4">Khách hàng</th>
                                            <th class="py-3 px-4 text-right">Tổng tiền</th>
                                            <th class="py-3 px-4 text-center">Phương thức thanh toán</th>
                                            <th class="py-3 px-4">Ghi chú</th>
                                            <th class="py-3 px-4 text-center">Trạng thái</th>
                                            <th class="py-3 px-4 text-center">Thao tác</th>
                                        </tr>
                                    </thead>
                                    <tbody class="divide-y divide-slate-100 font-medium text-slate-700">
                                        <template x-for="order in (filteredAdminOrders || adminRecentOrders)" :key="order.orderId">
                                            <tr class="hover:bg-slate-50 transition">
                                                <!-- Cột 1: Mã đơn hàng -->
                                                <td class="py-3.5 px-4">
                                                    <button @click="openAdminOrderDetail(order)" class="font-mono font-bold text-sky-600 hover:text-sky-800 hover:underline" x-text="order.orderId"></button>
                                                </td>

                                                <!-- Cột THỜI GIAN ĐẶT -->
                                                <td class="py-3.5 px-4 font-mono text-slate-600 text-xs" x-text="order.orderTime || order.orderDate || order.date || '29/10/2026 - 14:30'"></td>

                                                <!-- Cột 2: Khách hàng -->
                                                <td class="py-3.5 px-4">
                                                    <div class="font-bold text-slate-900" x-text="order.customerName"></div>
                                                    <div class="text-[11px] text-slate-400" x-text="order.customerEmail || order.customerPhone"></div>
                                                </td>

                                                <!-- Cột 3: Tổng tiền -->
                                                <td class="py-3.5 px-4 text-right font-black text-slate-900" x-text="formatCurrency(order.total)"></td>

                                                <!-- Cột 4: Phương thức thanh toán -->
                                                <td class="py-3.5 px-4 text-center">
                                                    <span class="inline-flex items-center gap-1.5 px-2.5 py-1 rounded-lg bg-slate-100 font-bold text-slate-700">
                                                        <i :class="order.paymentMethod === 'momo' ? 'fa-solid fa-wallet text-pink-600' : (order.paymentMethod === 'vietqr' ? 'fa-solid fa-qrcode text-blue-600' : 'fa-solid fa-money-bill-1-wave text-emerald-600')"></i>
                                                        <span x-text="order.paymentMethod.toUpperCase()"></span>
                                                    </span>
                                                </td>

                                                <!-- Cột 5: Ghi chú (truncate & hover full) -->
                                                <td class="py-3.5 px-4 max-w-xs">
                                                    <div class="truncate text-slate-500 cursor-pointer" :title="order.notes" x-text="order.notes || 'Không có ghi chú'"></div>
                                                </td>

                                                <!-- Cột 6: Trạng thái (Badge màu chuẩn) -->
                                                <td class="py-3.5 px-4 text-center">
                                                    <span :class="getOrderStatusBadgeClass(order.status)" class="px-2.5 py-1 rounded-full text-[11px] font-bold" x-text="getOrderStatusLabel(order.status)"></span>
                                                </td>

                                                <!-- Cột 7: Thao tác -->
                                                <td class="py-3.5 px-4 text-center">
                                                    <button @click="openAdminOrderDetail(order)" class="px-3 py-1.5 bg-sky-50 hover:bg-sky-100 text-sky-700 border border-sky-200 rounded-xl font-bold transition flex items-center gap-1 mx-auto">
                                                        <i class="fa-solid fa-eye text-xs"></i>
                                                        <span>Chi tiết</span>
                                                    </button>
                                                </td>
                                            </tr>
                                        </template>
                                    </tbody>
                                </table>
                            </div>

                            <!-- Pagination -->
                            <div class="p-4 border-t border-slate-100 flex items-center justify-between text-xs text-slate-500">
                                <span>Hiển thị 1 - 4 của 1,284 đơn hàng</span>
                                <div class="flex items-center gap-1">
                                    <button class="px-2.5 py-1 rounded-lg border border-slate-200 hover:bg-slate-50 disabled:opacity-50" disabled>Trang trước</button>
                                    <button class="px-2.5 py-1 rounded-lg bg-sky-600 text-white font-bold">1</button>
                                    <button class="px-2.5 py-1 rounded-lg border border-slate-200 hover:bg-slate-50">2</button>
                                    <button class="px-2.5 py-1 rounded-lg border border-slate-200 hover:bg-slate-50">3</button>
                                    <button class="px-2.5 py-1 rounded-lg border border-slate-200 hover:bg-slate-50">Trang sau</button>
                                </div>
                            </div>
                        </div>

                    </section>

                    <!-- ======================================================== -->
                    <!-- MODULE 3: QUẢN LÝ DỊCH VỤ (SERVICE MANAGEMENT) -->
                    <!-- ======================================================== -->
                    <section x-show="activeAdminTab === 'services'" class="space-y-4 animate-fadeIn">
                        
                        <div class="flex flex-col sm:flex-row sm:items-center justify-between gap-3 bg-white p-4 rounded-2xl border border-slate-200/80 shadow-xs">
                            <div>
                                <h2 class="text-xl font-black text-slate-900 flex items-center gap-2">
                                    <i class="fa-solid fa-scissors text-teal-600"></i>
                                    <span>Quản lý Dịch vụ & Đặt chỗ</span>
                                </h2>
                                <p class="text-xs text-slate-500">Theo dõi lịch hẹn Spa, Hotel, Grooming và quản lý hồ sơ thú cưng đặt chỗ.</p>
                            </div>

                            <div class="flex items-center gap-2">
                                <div class="relative w-64">
                                    <input type="text" x-model="adminServiceSearchQuery" placeholder="Tìm theo Tên khách, SĐT, Tên pet..." class="w-full bg-slate-50 border border-slate-200 rounded-xl pl-8 pr-3 py-1.5 text-xs focus:outline-none focus:border-teal-500 font-medium">
                                    <i class="fa-solid fa-magnifying-glass absolute left-2.5 top-1/2 -translate-y-1/2 text-slate-400 text-xs"></i>
                                </div>
                                <select x-model="adminServiceCategoryFilter" class="bg-slate-50 border border-slate-200 rounded-xl px-2.5 py-1.5 text-xs font-bold text-slate-700 focus:outline-none focus:border-teal-500">
                                    <option value="ALL">Tất cả gói</option>
                                    <option value="HOTEL">Hotel</option>
                                    <option value="SPA">Spa</option>
                                    <option value="GROOMING">Grooming</option>
                                </select>
                            </div>
                        </div>

                        <!-- Data Table 10 Cột Đúng Thứ Tự -->
                        <div class="bg-white rounded-2xl border border-slate-200/80 shadow-xs overflow-hidden">
                            <div class="overflow-x-auto">
                                <table class="w-full text-left text-xs">
                                    <thead class="bg-slate-50 text-slate-500 border-b border-slate-200 uppercase tracking-wider font-bold">
                                        <tr>
                                            <th class="py-3 px-3">Mã DV</th>
                                            <th class="py-3 px-3">Thời gian đặt</th>
                                            <th class="py-3 px-3">Khách hàng</th>
                                            <th class="py-3 px-3">Thú cưng</th>
                                            <th class="py-3 px-3 text-center">Gói DV</th>
                                            <th class="py-3 px-3">Thời gian</th>
                                            <th class="py-3 px-3 text-right">Tổng tiền</th>
                                            <th class="py-3 px-3 text-center">Phương thức</th>
                                            <th class="py-3 px-3 text-center">PetShip</th>
                                            <th class="py-3 px-3 text-center">Trạng thái</th>
                                            <th class="py-3 px-3 text-center">Thao tác</th>
                                        </tr>
                                    </thead>
                                    <tbody class="divide-y divide-slate-100 font-medium text-slate-700">
                                        <template x-for="srv in (filteredAdminServicesList || adminServicesList)" :key="srv.serviceId">
                                            <tr class="hover:bg-slate-50 transition">
                                                <!-- 1. Mã DV -->
                                                <td class="py-3.5 px-3">
                                                    <button @click="openAdminServiceDetail(srv)" class="font-mono font-bold text-teal-600 hover:underline" x-text="srv.serviceId"></button>
                                                </td>

                                                <!-- THỜI GIAN ĐẶT -->
                                                <td class="py-3.5 px-3 font-mono text-slate-600 text-[11px]" x-text="srv.createdAt || srv.timeBooked || '29/10/2026 15:45'"></td>

                                                <!-- 2. Khách hàng -->
                                                <td class="py-3.5 px-3">
                                                    <div class="font-bold text-slate-900" x-text="srv.customerName"></div>
                                                    <div class="text-[10px] text-slate-400" x-text="srv.customerPhone"></div>
                                                </td>

                                                <!-- 3. Thú cưng -->
                                                <td class="py-3.5 px-3">
                                                    <div class="flex items-center gap-2">
                                                        <img :src="srv.petAvatar" class="w-8 h-8 rounded-full object-cover border border-slate-200">
                                                        <div>
                                                            <div class="font-bold text-slate-900" x-text="srv.petName"></div>
                                                            <div class="text-[10px] text-slate-400" x-text="srv.petBreed"></div>
                                                        </div>
                                                    </div>
                                                </td>

                                                <!-- 4. Gói DV -->
                                                <td class="py-3.5 px-3 text-center">
                                                    <span :class="srv.servicePackage === 'Hotel' ? 'bg-indigo-100 text-indigo-800' : (srv.servicePackage === 'Spa' ? 'bg-pink-100 text-pink-800' : 'bg-teal-100 text-teal-800')" class="px-2 py-0.5 rounded-full text-[10px] font-bold" x-text="srv.servicePackage"></span>
                                                </td>

                                                <!-- 5. Thời gian -->
                                                <td class="py-3.5 px-3">
                                                    <div class="text-slate-800 font-semibold" x-text="srv.checkInTime"></div>
                                                    <div class="text-[10px] text-slate-400" x-text="'Ra: ' + srv.checkOutTime"></div>
                                                </td>

                                                <!-- 6. Tổng tiền -->
                                                <td class="py-3.5 px-3 text-right font-black text-slate-900" x-text="formatCurrency(srv.total)"></td>

                                                <!-- 7. Phương thức TT -->
                                                <td class="py-3.5 px-3 text-center font-bold text-slate-600" x-text="srv.paymentMethod"></td>

                                                <!-- 8. PetShip -->
                                                <td class="py-3.5 px-3 text-center">
                                                    <span :class="srv.petShipShipper === 'Không có' ? 'text-slate-400' : 'text-emerald-700 font-bold bg-emerald-50 px-2 py-0.5 rounded-md'" x-text="srv.petShipShipper"></span>
                                                </td>

                                                <!-- 9. Trạng thái -->
                                                <td class="py-3.5 px-3 text-center">
                                                    <span :class="srv.depositStatus === 'Đã cọc' ? 'bg-emerald-100 text-emerald-800' : 'bg-amber-100 text-amber-800'" class="px-2 py-0.5 rounded-full text-[10px] font-bold" x-text="srv.depositStatus"></span>
                                                </td>

                                                <!-- 10. Thao tác -->
                                                <td class="py-3.5 px-3 text-center">
                                                    <button @click="openAdminServiceDetail(srv)" class="px-2.5 py-1 bg-teal-50 hover:bg-teal-100 text-teal-700 border border-teal-200 rounded-lg font-bold transition">
                                                        Chi tiết
                                                    </button>
                                                </td>
                                            </tr>
                                        </template>
                                    </tbody>
                                </table>
                            </div>
                        </div>

                    </section>

                    <!-- ======================================================== -->
                    <!-- MODULE 4: QUẢN LÝ TỒN KHO (INVENTORY MANAGEMENT) -->
                    <!-- ======================================================== -->
                    <section x-show="activeAdminTab === 'inventory'" class="space-y-4 animate-fadeIn">
                        
                        <!-- Toolbar -->
                        <div class="flex flex-col sm:flex-row sm:items-center justify-between gap-3 bg-white p-4 rounded-2xl border border-slate-200/80 shadow-xs">
                            <div>
                                <h2 class="text-xl font-black text-slate-900 flex items-center gap-2">
                                    <i class="fa-solid fa-boxes-stacked text-amber-600"></i>
                                    <span>Quản lý Tồn Kho Hàng Hóa</span>
                                </h2>
                                <p class="text-xs text-slate-500">Kiểm soát định mức tồn, giá nhập trung bình và điều phối kho giữa các chi nhánh.</p>
                            </div>

                            <div class="flex flex-wrap items-center gap-2">
                                <div class="relative w-56">
                                    <input type="text" x-model="adminInventorySearchQuery" placeholder="Tìm theo SKU / tên SP..." class="w-full bg-slate-50 border border-slate-200 rounded-xl pl-8 pr-3 py-1.5 text-xs focus:outline-none focus:border-amber-500 font-medium">
                                    <i class="fa-solid fa-magnifying-glass absolute left-2.5 top-1/2 -translate-y-1/2 text-slate-400 text-xs"></i>
                                </div>
                                <select x-model="adminInventoryCategoryFilter" class="bg-slate-50 border border-slate-200 rounded-xl px-2.5 py-1.5 text-xs font-bold text-slate-700 focus:outline-none focus:border-amber-500">
                                    <option value="ALL">Tất cả danh mục</option>
                                    <option value="SELL">Dùng để bán</option>
                                    <option value="FACILITY">Dùng cho cơ sở</option>
                                </select>
                                <button @click="openAddProductModal()" class="px-3.5 py-1.5 bg-emerald-600 hover:bg-emerald-700 text-white rounded-xl text-xs font-bold shadow-xs transition flex items-center gap-1.5 cursor-pointer">
                                    <i class="fa-solid fa-plus text-xs"></i>
                                    <span>Nhập Thêm Kho</span>
                                </button>
                            </div>
                        </div>

                        <!-- Data Table 9 Cột Đúng Thứ Tự -->
                        <div class="bg-white rounded-2xl border border-slate-200/80 shadow-xs overflow-hidden">
                            <div class="overflow-x-auto">
                                <table class="w-full text-left text-xs">
                                    <thead class="bg-slate-50 text-slate-500 border-b border-slate-200 uppercase tracking-wider font-bold">
                                        <tr>
                                            <th class="py-3 px-3 text-center">
                                                <input type="checkbox" @change="toggleAllInventorySelection()" :checked="selectedInventorySKUs.length === inventoryItems.length && inventoryItems.length > 0" class="rounded text-sky-600 focus:ring-0">
                                            </th>
                                            <th class="py-3 px-3">SKU</th>
                                            <th class="py-3 px-3">Sản phẩm</th>
                                            <th class="py-3 px-3 text-center">Danh mục</th>
                                            <th class="py-3 px-3 text-right">Giá mua vào TB</th>
                                            <th class="py-3 px-3 text-right">Giá bán</th>
                                            <th class="py-3 px-3 text-center">Tổng tồn kho</th>
                                            <th class="py-3 px-3 text-center">Trạng thái</th>
                                            <th class="py-3 px-3 text-center">Thao tác</th>
                                        </tr>
                                    </thead>
                                    <tbody class="divide-y divide-slate-100 font-medium text-slate-700">
                                        <template x-for="item in (filteredInventoryItems || inventoryItems)" :key="item.sku">
                                            <tr class="hover:bg-slate-50 transition">
                                                <!-- Checkbox -->
                                                <td class="py-3.5 px-3 text-center">
                                                    <input type="checkbox" :checked="selectedInventorySKUs.includes(item.sku)" @change="toggleInventoryItemSelection(item.sku)" class="rounded text-sky-600 focus:ring-0">
                                                </td>

                                                <!-- SKU -->
                                                <td class="py-3.5 px-3 font-mono font-bold text-slate-800" x-text="item.sku"></td>

                                                <!-- Sản phẩm (Ảnh + Tên) -->
                                                <td class="py-3.5 px-3">
                                                    <div class="flex items-center gap-2.5">
                                                        <img :src="item.image" class="w-9 h-9 rounded-lg object-cover border border-slate-200 shrink-0">
                                                        <span class="font-bold text-slate-900" x-text="item.name"></span>
                                                    </div>
                                                </td>

                                                <!-- Danh mục -->
                                                <td class="py-3.5 px-3 text-center">
                                                    <span :class="item.category === 'Dùng để bán' ? 'bg-blue-100 text-blue-800' : 'bg-purple-100 text-purple-800'" class="px-2.5 py-0.5 rounded-full text-[10px] font-bold" x-text="item.category"></span>
                                                </td>

                                                <!-- Giá mua vào TB -->
                                                <td class="py-3.5 px-3 text-right font-medium text-slate-600" x-text="formatCurrency(item.buyPrice)"></td>

                                                <!-- Giá bán -->
                                                <td class="py-3.5 px-3 text-right font-bold text-slate-900" x-text="formatCurrency(item.sellPrice)"></td>

                                                <!-- Tổng tồn kho (Kèm logic note tự động trừ) -->
                                                <td class="py-3.5 px-3 text-center font-black text-slate-800">
                                                    <div x-text="(item.stock_quantity ?? item.stock) + ' ' + (item.unit || 'sản phẩm')"></div>
                                                    <div class="text-[9px] text-slate-400 font-normal">Tự động trừ khi bán</div>
                                                </td>

                                                <!-- Trạng thái (in_stock, low_stock, out_of_stock) -->
                                                <td class="py-3.5 px-3 text-center">
                                                    <span :class="((item.stock_quantity ?? item.stock) <= 0) ? 'bg-rose-100 text-rose-800 border border-rose-200' : (((item.stock_quantity ?? item.stock) < 10) ? 'bg-amber-100 text-amber-800 border border-amber-200' : 'bg-emerald-100 text-emerald-800 border border-emerald-200')" class="px-2.5 py-0.5 rounded-full text-[10px] font-bold" x-text="((item.stock_quantity ?? item.stock) <= 0) ? 'Hết hàng' : (((item.stock_quantity ?? item.stock) < 10) ? 'Sắp hết' : 'Còn hàng')"></span>
                                                </td>

                                                <!-- Thao tác: Nhập kho, Sửa, Xóa -->
                                                <td class="py-3.5 px-3 text-center">
                                                    <div class="flex items-center justify-center gap-1.5">
                                                        <button @click="openRestockModal(item)" class="p-1.5 text-emerald-600 hover:bg-emerald-50 rounded-lg transition cursor-pointer" title="Nhập thêm kho">
                                                            <i class="fa-solid fa-truck-ramp-box text-sm"></i>
                                                        </button>
                                                        <button @click="openEditProductModal(item)" class="p-1.5 text-sky-600 hover:bg-sky-50 rounded-lg transition cursor-pointer" title="Sửa thông tin">
                                                            <i class="fa-solid fa-pen-to-square text-sm"></i>
                                                        </button>
                                                        <button @click="deleteInventoryProduct(item)" class="p-1.5 text-rose-600 hover:bg-rose-50 rounded-lg transition cursor-pointer" title="Xóa sản phẩm">
                                                            <i class="fa-solid fa-trash-can text-sm"></i>
                                                        </button>
                                                    </div>
                                                </td>
                                            </tr>
                                        </template>
                                    </tbody>
                                </table>
                            </div>

                            <!-- Footer pagination -->
                            <div class="p-4 border-t border-slate-100 flex items-center justify-between text-xs text-slate-500">
                                <span>Hiển thị 8 của 8 mặt hàng</span>
                                <span class="text-slate-400">Trang 1 / 1</span>
                            </div>
                        </div>

                    </section>

                    <!-- ======================================================== -->
                    <!-- MODULE 5: QUẢN LÝ HOTEL (HOTEL MANAGEMENT) -->
                    <!-- ======================================================== -->
                    <section x-show="activeAdminTab === 'hotel'" class="space-y-6 animate-fadeIn">
                        
                        <!-- Top Header & 2 Sub-Tabs -->
                        <div class="bg-white p-5 rounded-2xl border border-slate-200/80 shadow-xs space-y-4">
                            <div class="flex flex-col sm:flex-row sm:items-center justify-between gap-3">
                                <div>
                                    <h2 class="text-xl font-black text-slate-900 flex items-center gap-2">
                                        <i class="fa-solid fa-hotel text-indigo-600"></i>
                                        <span>Quản lý Khách sạn Thú cưng (Pet Hotel 5 Sao)</span>
                                    </h2>
                                    <p class="text-xs text-slate-500">Sơ đồ 40 phòng trực quan, đồng bộ trạng thái lưu trú và gán mã dịch vụ đã cọc.</p>
                                </div>

                                <!-- Sub-tabs: 20 Phòng Chó / 20 Phòng Mèo -->
                                <div class="inline-flex rounded-xl p-1 bg-slate-100 border border-slate-200 text-xs font-bold">
                                    <button @click="activeHotelSubTab = 'dog'" :class="activeHotelSubTab === 'dog' ? 'bg-indigo-600 text-white shadow-xs' : 'text-slate-600 hover:text-slate-900'" class="px-4 py-2 rounded-lg transition flex items-center gap-2">
                                        <i class="fa-solid fa-dog"></i>
                                        <span>20 Phòng Hotel Chó</span>
                                    </button>
                                    <button @click="activeHotelSubTab = 'cat'" :class="activeHotelSubTab === 'cat' ? 'bg-indigo-600 text-white shadow-xs' : 'text-slate-600 hover:text-slate-900'" class="px-4 py-2 rounded-lg transition flex items-center gap-2">
                                        <i class="fa-solid fa-cat"></i>
                                        <span>20 Phòng Hotel Mèo</span>
                                    </button>
                                </div>
                            </div>

                            <!-- Toolbar Filter nhanh trạng thái phòng -->
                            <div class="flex flex-wrap items-center justify-between gap-3 pt-2 border-t border-slate-100">
                                <div class="flex flex-wrap items-center gap-2 text-xs font-semibold">
                                    <span class="text-slate-400 mr-1">Lọc trạng thái:</span>
                                    <button @click="hotelStatusFilter = 'ALL'" :class="hotelStatusFilter === 'ALL' ? 'bg-slate-800 text-white font-bold' : 'bg-slate-100 text-slate-700'" class="px-3 py-1 rounded-lg transition">Tất cả (20)</button>
                                    <button @click="hotelStatusFilter = 'available'" :class="hotelStatusFilter === 'available' ? 'bg-emerald-600 text-white font-bold' : 'bg-emerald-50 text-emerald-800 border border-emerald-200'" class="px-3 py-1 rounded-lg transition">Phòng trống</button>
                                    <button @click="hotelStatusFilter = 'reserved'" :class="hotelStatusFilter === 'reserved' ? 'bg-amber-600 text-white font-bold' : 'bg-amber-50 text-amber-800 border border-amber-200'" class="px-3 py-1 rounded-lg transition">Đã cọc</button>
                                    <button @click="hotelStatusFilter = 'occupied'" :class="hotelStatusFilter === 'occupied' ? 'bg-sky-600 text-white font-bold' : 'bg-sky-50 text-sky-800 border border-sky-200'" class="px-3 py-1 rounded-lg transition">Đang sử dụng</button>
                                    <button @click="hotelStatusFilter = 'cleaning'" :class="hotelStatusFilter === 'cleaning' ? 'bg-purple-600 text-white font-bold' : 'bg-purple-50 text-purple-800 border border-purple-200'" class="px-3 py-1 rounded-lg transition">Đang dọn dẹp</button>
                                </div>

                                <div class="text-xs text-slate-500 font-medium">
                                    <i class="fa-solid fa-circle-info text-sky-600 mr-1"></i> Click vào phòng để đổi trạng thái hoặc gán đơn cọc.
                                </div>
                            </div>
                        </div>

                        <!-- Grid 5 cột × 4 hàng (20 Phòng) cho Sub-tab Chó -->
                        <div x-show="activeHotelSubTab === 'dog'" class="grid grid-cols-2 sm:grid-cols-3 md:grid-cols-4 lg:grid-cols-5 gap-4">
                            <template x-for="room in dogRooms" :key="room.id">
                                <div x-show="hotelStatusFilter === 'ALL' || hotelStatusFilter === room.status"
                                     @click="handleRoomClick(room)"
                                     class="p-4 rounded-2xl border-2 transition-all duration-200 cursor-pointer hover:shadow-md transform hover:-translate-y-0.5 select-none relative"
                                     :class="getRoomCardClass(room.status)">
                                    
                                    <div class="flex justify-between items-start">
                                        <div class="font-black text-lg" x-text="room.id"></div>
                                        <span class="text-[10px] font-black px-2 py-0.5 rounded-full uppercase" :class="getRoomBadgeClass(room.status)" x-text="getRoomStatusText(room.status)"></span>
                                    </div>

                                    <!-- Conditional Rendering: Mã DV nếu đang sử dụng -->
                                    <div class="mt-3">
                                        <template x-if="room.status === 'occupied'">
                                            <div class="bg-white/80 backdrop-blur rounded-xl p-2 border border-sky-200 space-y-0.5">
                                                <div class="text-[10px] text-sky-700 font-bold uppercase tracking-wider">Mã Dịch Vụ:</div>
                                                <div class="text-xs font-black text-sky-900 font-mono" x-text="room.serviceId"></div>
                                                <div class="text-[10px] text-slate-600 truncate" x-text="room.petName + ' (' + room.customerName + ')'"></div>
                                            </div>
                                        </template>

                                        <template x-if="room.status === 'reserved'">
                                            <div class="text-[11px] font-bold text-amber-800">
                                                Khách đã đặt trước
                                            </div>
                                        </template>

                                        <template x-if="room.status === 'available'">
                                            <div class="text-[11px] font-bold text-emerald-800">
                                                Sẵn sàng đón bé
                                            </div>
                                        </template>

                                        <template x-if="room.status === 'cleaning'">
                                            <div class="text-[11px] font-bold text-purple-800">
                                                Khử trùng ozone
                                            </div>
                                        </template>
                                    </div>
                                </div>
                            </template>
                        </div>

                        <!-- Grid 5 cột × 4 hàng (20 Phòng) cho Sub-tab Mèo -->
                        <div x-show="activeHotelSubTab === 'cat'" class="grid grid-cols-2 sm:grid-cols-3 md:grid-cols-4 lg:grid-cols-5 gap-4">
                            <template x-for="room in catRooms" :key="room.id">
                                <div x-show="hotelStatusFilter === 'ALL' || hotelStatusFilter === room.status"
                                     @click="handleRoomClick(room)"
                                     class="p-4 rounded-2xl border-2 transition-all duration-200 cursor-pointer hover:shadow-md transform hover:-translate-y-0.5 select-none relative"
                                     :class="getRoomCardClass(room.status)">
                                    
                                    <div class="flex justify-between items-start">
                                        <div class="font-black text-lg" x-text="room.id"></div>
                                        <span class="text-[10px] font-black px-2 py-0.5 rounded-full uppercase" :class="getRoomBadgeClass(room.status)" x-text="getRoomStatusText(room.status)"></span>
                                    </div>

                                    <!-- Conditional Rendering: Mã DV nếu đang sử dụng -->
                                    <div class="mt-3">
                                        <template x-if="room.status === 'occupied'">
                                            <div class="bg-white/80 backdrop-blur rounded-xl p-2 border border-sky-200 space-y-0.5">
                                                <div class="text-[10px] text-sky-700 font-bold uppercase tracking-wider">Mã Dịch Vụ:</div>
                                                <div class="text-xs font-black text-sky-900 font-mono" x-text="room.serviceId"></div>
                                                <div class="text-[10px] text-slate-600 truncate" x-text="room.petName + ' (' + room.customerName + ')'"></div>
                                            </div>
                                        </template>

                                        <template x-if="room.status === 'reserved'">
                                            <div class="text-[11px] font-bold text-amber-800">
                                                Khách đã đặt trước
                                            </div>
                                        </template>

                                        <template x-if="room.status === 'available'">
                                            <div class="text-[11px] font-bold text-emerald-800">
                                                Sẵn sàng đón bé
                                            </div>
                                        </template>

                                        <template x-if="room.status === 'cleaning'">
                                            <div class="text-[11px] font-bold text-purple-800">
                                                Khử trùng ozone
                                            </div>
                                        </template>
                                    </div>
                                </div>
                            </template>
                        </div>

                        <!-- Queue List: Danh sách mã dịch vụ đã cọc (Mục 4) -->
                        <div class="bg-white p-5 rounded-2xl border border-slate-200/80 shadow-xs space-y-3">
                            <div class="flex items-center justify-between">
                                <h3 class="text-sm font-bold text-slate-900 flex items-center gap-2">
                                    <i class="fa-solid fa-list-check text-amber-600"></i>
                                    <span>Những mã dịch vụ (đã cọc) đang chờ xếp phòng:</span>
                                </h3>
                                <span class="text-xs text-slate-500 font-medium">Click vào một mã dịch vụ bên dưới, sau đó click vào một "Phòng trống" ở trên để gán.</span>
                            </div>

                            <div class="flex flex-wrap gap-2.5 pt-1">
                                <template x-for="item in hotelDepositQueue" :key="item.serviceId">
                                    <button @click="selectQueueForAssignment(item)"
                                            :class="selectedQueueForAssignment && selectedQueueForAssignment.serviceId === item.serviceId ? 'bg-amber-600 text-white font-black ring-4 ring-amber-200' : 'bg-amber-50 hover:bg-amber-100 text-amber-900 border border-amber-200 font-bold'"
                                            class="px-3.5 py-2 rounded-xl text-xs transition flex items-center gap-2 shadow-2xs">
                                        <i class="fa-solid fa-tag"></i>
                                        <span class="font-mono" x-text="item.serviceId"></span>
                                        <span>-</span>
                                        <span x-text="item.petName + ' (' + item.customerName + ')'"></span>
                                        <span class="text-[10px] bg-white/40 px-1.5 py-0.2 rounded" x-text="item.checkIn"></span>
                                    </button>
                                </template>

                                <div x-show="hotelDepositQueue.length === 0" class="text-xs text-slate-400 italic">
                                    Không có mã dịch vụ chờ xếp phòng.
                                </div>
                            </div>
                        </div>

                    </section>

                    <!-- ======================================================== -->
                    <!-- MODULE 6: QUẢN LÝ NHÂN SỰ (STAFF MANAGEMENT) -->
                    <!-- ======================================================== -->
                    <section x-show="activeAdminTab === 'staff'" class="space-y-6 animate-fadeIn">

                        <!-- ==================== HR AI AGENT MODULE (F1 - F6) ==================== -->
<div class="space-y-6">
  <!-- TOP HEADER & THANH CẤU HÌNH BRAIN GEMINI API + QUÉT MODEL TỰ ĐỘNG -->
  <header class="bg-white border border-slate-200 rounded-2xl shadow-sm">
    <div class="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8 py-3">
      <div class="flex flex-col lg:flex-row lg:items-center lg:justify-between gap-3">
        <!-- Brand Identity PetCare360 -->
        <div class="flex items-center justify-between">
          <div class="flex items-center gap-3">
            <div class="w-10 h-10 rounded-xl bg-gradient-to-br from-orange-500 to-orange-600 text-white flex items-center justify-center shadow-md shadow-orange-500/20 shrink-0">
              <i class="fa-solid fa-paw text-lg"></i>
            </div>
            <div>
              <div class="flex items-center gap-2">
                <h2 class="text-base sm:text-lg font-extrabold tracking-tight text-slate-900">
                  PetCare<span class="text-orange-500">360</span> <span class="font-semibold text-slate-500">HR AI</span>
                </h2>
                <span class="hidden sm:inline-flex items-center gap-1 px-2 py-0.5 rounded-full text-[11px] font-semibold bg-orange-50 text-orange-600 border border-orange-200">
                  <span class="w-1.5 h-1.5 rounded-full bg-orange-500 animate-pulse"></span>
                  88 NTMK, Q.1
                </span>
              </div>
              <p class="text-xs text-slate-500">Spa • Grooming • Pet Hotel 40 Phòng • PetShip</p>
            </div>
          </div>

          <!-- Status Badge Mobile -->
          <div class="lg:hidden">
            <span
              class="inline-flex items-center gap-1.5 px-2.5 py-1 rounded-full text-xs font-medium"
              :class="hrAgent.apiKey ? 'bg-emerald-50 text-emerald-700 border border-emerald-200' : 'bg-amber-50 text-amber-700 border border-amber-200'"
            >
              <i class="fa-solid" :class="hrAgent.apiKey ? 'fa-brain' : 'fa-flask'"></i>
              <span x-text="hrAgent.apiKey ? 'AI Live' : 'Demo Mode'"></span>
            </span>
          </div>
        </div>

        <!-- Gemini Brain Config Bar -->
        <div class="flex flex-col sm:flex-row items-stretch sm:items-center gap-2 bg-slate-50 p-2 rounded-xl border border-slate-200">
          <!-- API Key Input -->
          <div class="relative flex-1 min-w-[210px]">
            <div class="absolute inset-y-0 left-0 pl-3 flex items-center pointer-events-none text-slate-400">
              <i class="fa-solid fa-key text-xs"></i>
            </div>
            <input
              :type="hrAgent.showApiKey ? 'text' : 'password'"
              x-model="hrAgent.apiKey"
              @input="hrAgent.saveApiConfig()"
              placeholder="Google AI Studio API Key..."
              class="w-full pl-8 pr-8 py-1.5 text-xs bg-white border border-slate-200 rounded-lg focus:outline-none focus:ring-2 focus:ring-orange-500/30 focus:border-orange-500 text-slate-700"
            />
            <button
              type="button"
              @click="hrAgent.showApiKey = !hrAgent.showApiKey"
              class="absolute inset-y-0 right-0 pr-2.5 flex items-center text-slate-400 hover:text-slate-600 cursor-pointer"
              title="Hiện/Ẩn API Key"
            >
              <i class="fa-solid text-xs" :class="hrAgent.showApiKey ? 'fa-eye-slash' : 'fa-eye'"></i>
            </button>
          </div>

          <!-- Scan Models Button -->
          <button
            type="button"
            @click="hrAgent.scanAvailableModels()"
            :disabled="hrAgent.isScanningModels"
            class="inline-flex items-center justify-center gap-1.5 px-3 py-1.5 rounded-lg text-xs font-semibold bg-orange-500 hover:bg-orange-600 disabled:opacity-60 text-white shadow-sm transition cursor-pointer shrink-0"
          >
            <i class="fa-solid" :class="hrAgent.isScanningModels ? 'fa-spinner fa-spin' : 'fa-satellite-dish'"></i>
            <span x-text="hrAgent.isScanningModels ? 'Đang quét...' : 'Quét các Model có sẵn'"></span>
          </button>

          <!-- Model Selector Dropdown -->
          <div class="relative min-w-[185px]">
            <select
              x-model="hrAgent.selectedModel"
              @change="hrAgent.saveApiConfig()"
              class="w-full pl-3 pr-7 py-1.5 text-xs font-medium bg-white border border-slate-200 rounded-lg focus:outline-none focus:ring-2 focus:ring-orange-500/30 focus:border-orange-500 text-slate-700 appearance-none cursor-pointer"
            >
              <template x-for="model in hrAgent.availableModels" :key="model.id">
                <option :value="model.id" x-text="model.label"></option>
              </template>
            </select>
            <div class="absolute inset-y-0 right-0 pr-2.5 flex items-center pointer-events-none text-slate-400">
              <i class="fa-solid fa-chevron-down text-[10px]"></i>
            </div>
          </div>
        </div>
      </div>

      <!-- NAVIGATION TABS (6 CHỨC NĂNG HR: FUNCTION 1 -> FUNCTION 6) -->
      <nav class="mt-3 pt-2.5 border-t border-slate-100 flex items-center gap-1.5 overflow-x-auto pb-1">
        <button
          type="button"
          @click="hrAgent.activeTab = 'recruitment'"
          :class="hrAgent.activeTab === 'recruitment'
            ? 'bg-orange-500 text-white shadow-sm shadow-orange-500/20'
            : 'bg-white text-slate-600 hover:bg-orange-50 hover:text-orange-600 border border-slate-200'"
          class="inline-flex items-center gap-2 px-3.5 py-2 rounded-xl text-xs font-semibold transition whitespace-nowrap cursor-pointer"
        >
          <i class="fa-solid fa-robot"></i>
          <span>F1 & F2: Tuyển dụng AI & Phòng họp</span>
        </button>

        <button
          type="button"
          @click="hrAgent.activeTab = 'employees'"
          :class="hrAgent.activeTab === 'employees'
            ? 'bg-orange-500 text-white shadow-sm shadow-orange-500/20'
            : 'bg-white text-slate-600 hover:bg-orange-50 hover:text-orange-600 border border-slate-200'"
          class="inline-flex items-center gap-2 px-3.5 py-2 rounded-xl text-xs font-semibold transition whitespace-nowrap cursor-pointer"
        >
          <i class="fa-solid fa-users-gear"></i>
          <span>F3: Hồ sơ, Phân ca & COL/KPI</span>
        </button>

        <button
          type="button"
          @click="hrAgent.activeTab = 'training'"
          :class="hrAgent.activeTab === 'training'
            ? 'bg-orange-500 text-white shadow-sm shadow-orange-500/20'
            : 'bg-white text-slate-600 hover:bg-orange-50 hover:text-orange-600 border border-slate-200'"
          class="inline-flex items-center gap-2 px-3.5 py-2 rounded-xl text-xs font-semibold transition whitespace-nowrap cursor-pointer"
        >
          <i class="fa-solid fa-graduation-cap"></i>
          <span>F4: Đào tạo (SOP & Tập trung)</span>
        </button>

        <button
          type="button"
          @click="hrAgent.activeTab = 'incentives'"
          :class="hrAgent.activeTab === 'incentives'
            ? 'bg-orange-500 text-white shadow-sm shadow-orange-500/20'
            : 'bg-white text-slate-600 hover:bg-orange-50 hover:text-orange-600 border border-slate-200'"
          class="inline-flex items-center gap-2 px-3.5 py-2 rounded-xl text-xs font-semibold transition whitespace-nowrap cursor-pointer"
        >
          <i class="fa-solid fa-award"></i>
          <span>F5: Thưởng KPI & Teambuilding</span>
        </button>

        <button
          type="button"
          @click="hrAgent.activeTab = 'attendance'"
          :class="hrAgent.activeTab === 'attendance'
            ? 'bg-orange-500 text-white shadow-sm shadow-orange-500/20'
            : 'bg-white text-slate-600 hover:bg-orange-50 hover:text-orange-600 border border-slate-200'"
          class="inline-flex items-center gap-2 px-3.5 py-2 rounded-xl text-xs font-semibold transition whitespace-nowrap cursor-pointer"
        >
          <i class="fa-solid fa-fingerprint"></i>
          <span>F6: Chấm công 1 chạm</span>
          <span
            class="px-1.5 py-0.5 rounded-full text-[10px]"
            :class="hrAgent.activeTab === 'attendance' ? 'bg-white/20 text-white' : 'bg-orange-100 text-orange-700'"
            x-text="hrAgent.todayCheckedInCount + '/8'"
          ></span>
        </button>
      </nav>
    </div>
  </header>

  <!-- MAIN WORKSPACE CONTAINER -->
  <div class="max-w-7xl w-full mx-auto">
    <!-- Banner nhắc nhở chế độ Demo nếu chưa nhập API Key -->
    <div
      x-show="!hrAgent.apiKey"
      x-cloak
      class="mb-5 bg-amber-50 border border-amber-200 rounded-2xl p-3.5 flex flex-col sm:flex-row sm:items-center justify-between gap-3"
    >
      <div class="flex items-start sm:items-center gap-3">
        <div class="w-8 h-8 rounded-xl bg-amber-100 text-amber-600 flex items-center justify-center shrink-0 mt-0.5 sm:mt-0">
          <i class="fa-solid fa-circle-info"></i>
        </div>
        <div class="text-xs text-amber-900">
          <span class="font-bold">Đang chạy ở Chế độ Mô phỏng Thông minh (Demo Mode):</span>
          Bạn có thể dùng thử toàn bộ tính năng ngay bây giờ. Để kết nối Brain Gemini thực tế, hãy dán <strong>Google AI Studio API Key</strong> ở thanh phía trên và bấm <strong>"Quét các Model có sẵn"</strong>.
        </div>
      </div>
      <span class="text-[11px] font-semibold text-amber-700 bg-amber-100/80 px-2.5 py-1 rounded-lg self-start sm:self-center shrink-0">
        Key chỉ lưu trên trình duyệt của bạn
      </span>
    </div>

    <!-- FUNCTION 1 & 2: TUYỂN DỤNG VỚI 2 AI AGENT & PHÒNG HỌP TỐI ĐA 5 LƯỢT -->
    <section x-show="hrAgent.activeTab === 'recruitment'" x-cloak class="space-y-6">
      <div class="grid grid-cols-1 lg:grid-cols-12 gap-6">
        <!-- AGENT 1: MS. ROSY HR ADMIN (5 Columns) -->
        <div class="lg:col-span-5 bg-white rounded-2xl border border-slate-200 shadow-sm flex flex-col h-[620px]">
          <div class="p-4 border-b border-slate-100 flex items-center justify-between bg-gradient-to-r from-orange-50/80 to-white rounded-t-2xl">
            <div class="flex items-center gap-3">
              <div class="relative">
                <div class="w-11 h-11 rounded-2xl bg-orange-500 text-white flex items-center justify-center font-bold text-base shadow-sm">
                  <i class="fa-solid fa-user-tie"></i>
                </div>
                <span class="absolute -bottom-0.5 -right-0.5 w-3.5 h-3.5 rounded-full bg-emerald-500 border-2 border-white"></span>
              </div>
              <div>
                <div class="flex items-center gap-1.5">
                  <h3 class="text-sm font-bold text-slate-900">Agent 1: Ms. Rosy</h3>
                  <span class="px-2 py-0.5 rounded-full text-[10px] font-bold bg-orange-100 text-orange-700">HR Admin</span>
                </div>
                <p class="text-xs text-slate-500">Tư vấn nhân sự, ngân sách & chốt phỏng vấn</p>
              </div>
            </div>
            <button
              type="button"
              @click="hrAgent.resetRosyChat()"
              class="text-xs text-slate-400 hover:text-orange-600 p-2 rounded-lg hover:bg-orange-50 transition cursor-pointer"
              title="Làm mới hội thoại"
            >
              <i class="fa-solid fa-rotate-right"></i>
            </button>
          </div>

          <div class="px-4 py-2 bg-slate-50 border-b border-slate-100 flex flex-wrap items-center gap-1.5 text-[11px]">
            <span class="font-semibold text-slate-600"><i class="fa-solid fa-coins text-orange-500 mr-1"></i>Định mức tuyển:</span>
            <span class="px-2 py-0.5 rounded-md bg-white border border-slate-200 text-slate-700">Phổ thông: <b>2-5tr</b></span>
            <span class="px-2 py-0.5 rounded-md bg-white border border-slate-200 text-slate-700">Senior: <b>5-7tr</b></span>
            <span class="px-2 py-0.5 rounded-md bg-white border border-slate-200 text-slate-700">Manager: <b>20-30tr</b></span>
          </div>

          <div id="rosyChatBox" class="flex-1 overflow-y-auto p-4 space-y-3 bg-slate-50/40">
            <template x-for="(msg, idx) in hrAgent.rosyMessages" :key="idx">
              <div class="flex flex-col" :class="msg.role === 'user' ? 'items-end' : 'items-start'">
                <div class="flex items-center gap-1.5 mb-1 px-1">
                  <span class="text-[11px] font-semibold" :class="msg.role === 'user' ? 'text-slate-500' : 'text-orange-600'" x-text="msg.role === 'user' ? 'Bạn (Admin)' : 'Ms. Rosy HR'"></span>
                  <span class="text-[10px] text-slate-400" x-text="msg.time"></span>
                </div>
                <div
                  class="max-w-[88%] rounded-2xl px-3.5 py-2.5 text-xs leading-relaxed shadow-sm whitespace-pre-line"
                  :class="msg.role === 'user'
                    ? 'bg-orange-500 text-white rounded-tr-sm'
                    : 'bg-white text-slate-700 border border-slate-200 rounded-tl-sm'"
                  x-text="msg.text"
                ></div>
              </div>
            </template>

            <div x-show="hrAgent.isRosyTyping" class="flex items-center gap-2 text-xs text-slate-500 px-2">
              <div class="flex gap-1 bg-white border border-slate-200 px-3 py-2 rounded-2xl">
                <span class="w-1.5 h-1.5 rounded-full bg-orange-500 animate-bounce"></span>
                <span class="w-1.5 h-1.5 rounded-full bg-orange-500 animate-bounce" style="animation-delay: 0.15s"></span>
                <span class="w-1.5 h-1.5 rounded-full bg-orange-500 animate-bounce" style="animation-delay: 0.3s"></span>
              </div>
              <span>Ms. Rosy đang phản hồi...</span>
            </div>
          </div>

          <div class="px-3 pt-2 pb-1 bg-white border-t border-slate-100 flex items-center gap-1.5 overflow-x-auto">
            <button
              type="button"
              @click="hrAgent.sendQuickRosyPrompt('Tính ngân sách tuyển 2 Senior Groomer và 1 nhân viên chăm sóc Hotel cho cơ sở 88 Nguyễn Thị Minh Khai?')"
              class="text-[11px] px-2.5 py-1 rounded-full bg-orange-50 hover:bg-orange-100 text-orange-700 font-medium whitespace-nowrap transition cursor-pointer"
            >
              + Tính ngân sách tuyển dụng
            </button>
            <button
              type="button"
              @click="hrAgent.sendQuickRosyPrompt('Giải thích quy tắc lọc ứng viên theo mô hình ASK và 4 nhóm động lực tại PetCare360?')"
              class="text-[11px] px-2.5 py-1 rounded-full bg-slate-100 hover:bg-slate-200 text-slate-700 font-medium whitespace-nowrap transition cursor-pointer"
            >
              + Quy tắc ASK & 4 Nhóm động lực
            </button>
          </div>

          <form @submit.prevent="hrAgent.sendRosyChat()" class="p-3 bg-white rounded-b-2xl flex items-center gap-2">
            <input
              type="text"
              x-model="hrAgent.rosyInput"
              placeholder="Hỏi Ms. Rosy về tuyển dụng, ngân sách, chính sách..."
              class="flex-1 px-3.5 py-2 text-xs bg-slate-50 border border-slate-200 rounded-xl focus:outline-none focus:ring-2 focus:ring-orange-500/30 focus:border-orange-500"
            />
            <button
              type="submit"
              :disabled="!hrAgent.rosyInput.trim() || hrAgent.isRosyTyping"
              class="px-4 py-2 rounded-xl bg-orange-500 hover:bg-orange-600 disabled:opacity-50 text-white text-xs font-semibold shadow-sm transition cursor-pointer"
            >
              <i class="fa-solid fa-paper-plane"></i>
            </button>
          </form>
        </div>

        <!-- AGENT 2: MS. LUCY — CV.PDF SCANNER & 4-CRITERIA EXTRACTOR (7 Columns) -->
        <div class="lg:col-span-7 bg-white rounded-2xl border border-slate-200 shadow-sm flex flex-col min-h-[620px]">
          <div class="p-4 border-b border-slate-100 flex flex-wrap items-center justify-between gap-2 bg-gradient-to-r from-slate-50 to-white rounded-t-2xl">
            <div class="flex items-center gap-3">
              <div class="w-11 h-11 rounded-2xl bg-slate-800 text-white flex items-center justify-center font-bold text-base shadow-sm">
                <i class="fa-solid fa-file-pdf text-orange-400"></i>
              </div>
              <div>
                <div class="flex items-center gap-1.5">
                  <h3 class="text-sm font-bold text-slate-900">Agent 2: Ms. Lucy</h3>
                  <span class="px-2 py-0.5 rounded-full text-[10px] font-bold bg-slate-100 text-slate-700">CV Screener (PDF.js)</span>
                </div>
                <p class="text-xs text-slate-500">Đọc file CV.pdf & phân loại chuẩn 4 tiêu chí tuyển dụng</p>
              </div>
            </div>

            <div class="flex flex-wrap items-center gap-1.5">
              <button
                type="button"
                x-show="hrAgent.cvRawText"
                @click="hrAgent.analyzeCvWithLucy(hrAgent.cvRawText)"
                :disabled="hrAgent.isAnalyzingCv"
                class="px-2.5 py-1.5 rounded-lg text-[11px] font-bold bg-orange-500 hover:bg-orange-600 disabled:opacity-60 text-white shadow-xs transition cursor-pointer"
                title="Gửi văn bản CV hiện tại cho Gemini AI phân tích lại 4 tiêu chí"
              >
                <i class="fa-solid mr-1" :class="hrAgent.isAnalyzingCv ? 'fa-spinner fa-spin' : 'fa-microchip'"></i>
                <span x-text="hrAgent.isAnalyzingCv ? 'Đang phân tích...' : 'Phân tích CV'"></span>
              </button>
              <button
                type="button"
                @click="hrAgent.loadSampleCv('senior_groomer')"
                class="px-2.5 py-1.5 rounded-lg text-[11px] font-semibold bg-emerald-50 hover:bg-emerald-100 text-emerald-700 border border-emerald-200 transition cursor-pointer"
                title="Nạp CV mẫu ứng viên đạt chuẩn"
              >
                <i class="fa-solid fa-wand-magic-sparkles mr-1"></i>CV Mẫu 1 (Đạt)
              </button>
              <button
                type="button"
                @click="hrAgent.loadSampleCv('warning_group1')"
                class="px-2.5 py-1.5 rounded-lg text-[11px] font-semibold bg-rose-50 hover:bg-rose-100 text-rose-700 border border-rose-200 transition cursor-pointer"
                title="Nạp CV mẫu ứng viên có dấu hiệu Nhóm 1 / nhầm thú y"
              >
                <i class="fa-solid fa-triangle-exclamation mr-1"></i>CV Mẫu 2 (Cảnh báo)
              </button>
            </div>
          </div>

          <div class="p-4 flex-1 flex flex-col space-y-4 overflow-y-auto">
            <div class="border-2 border-dashed border-slate-200 hover:border-orange-400 rounded-2xl p-4 bg-slate-50/70 transition text-center">
              <input
                type="file"
                id="cvPdfInput"
                accept=".pdf,application/pdf"
                @change="hrAgent.handlePdfUpload($event)"
                class="hidden"
              />
              <label for="cvPdfInput" class="cursor-pointer flex flex-col sm:flex-row items-center justify-center gap-3">
                <div class="w-10 h-10 rounded-xl bg-orange-100 text-orange-600 flex items-center justify-center shrink-0">
                  <i class="fa-solid" :class="(hrAgent.isParsingCv || hrAgent.isAnalyzingCv) ? 'fa-spinner fa-spin' : 'fa-cloud-arrow-up'"></i>
                </div>
                <div class="text-left">
                  <p class="text-xs font-bold text-slate-800">
                    <span x-text="hrAgent.cvFileName ? 'Đã tải: ' + hrAgent.cvFileName : 'Tải lên file CV.pdf từ máy tính của bạn'"></span>
                  </p>
                  <p class="text-[11px] text-slate-500">
                    <span x-show="!hrAgent.isParsingCv && !hrAgent.isAnalyzingCv">PDF.js trích xuất văn bản trên trình duyệt & tự động gửi Gemini AI phân tích 4 tiêu chí.</span>
                    <span x-show="hrAgent.isParsingCv" class="text-orange-600 font-semibold">Đang dùng PDF.js trích xuất văn bản thô từ file PDF...</span>
                    <span x-show="hrAgent.isAnalyzingCv" class="text-orange-600 font-semibold">Ms. Lucy đang gửi văn bản thô cho Gemini AI phân tích 4 tiêu chí...</span>
                  </p>
                </div>
                <span class="px-3 py-1.5 rounded-xl bg-orange-500 hover:bg-orange-600 text-white text-xs font-semibold shadow-sm shrink-0">
                  Chọn file CV.pdf
                </span>
              </label>
            </div>

            <div class="grid grid-cols-1 sm:grid-cols-2 gap-3 flex-1">
              <div class="p-3.5 rounded-xl bg-slate-50 border border-slate-200/80 flex flex-col">
                <div class="flex items-center justify-between gap-2 mb-2">
                  <div class="flex items-center gap-2">
                    <span class="w-6 h-6 rounded-lg bg-blue-100 text-blue-600 flex items-center justify-center text-xs font-bold">1</span>
                    <h4 class="text-xs font-bold text-slate-800 uppercase tracking-wide">Info (Thông tin cá nhân)</h4>
                  </div>
                  <i x-show="hrAgent.isAnalyzingCv" class="fa-solid fa-spinner fa-spin text-xs text-orange-500"></i>
                </div>
                <p class="text-xs text-slate-600 leading-relaxed whitespace-pre-line flex-1" x-text="hrAgent.cvStructured.info"></p>
              </div>

              <div class="p-3.5 rounded-xl bg-slate-50 border border-slate-200/80 flex flex-col">
                <div class="flex items-center justify-between gap-2 mb-2">
                  <div class="flex items-center gap-2">
                    <span class="w-6 h-6 rounded-lg bg-purple-100 text-purple-600 flex items-center justify-center text-xs font-bold">2</span>
                    <h4 class="text-xs font-bold text-slate-800 uppercase tracking-wide">Education (Học vấn)</h4>
                  </div>
                  <i x-show="hrAgent.isAnalyzingCv" class="fa-solid fa-spinner fa-spin text-xs text-orange-500"></i>
                </div>
                <p class="text-xs text-slate-600 leading-relaxed whitespace-pre-line flex-1" x-text="hrAgent.cvStructured.education"></p>
              </div>

              <div class="p-3.5 rounded-xl bg-slate-50 border border-slate-200/80 flex flex-col">
                <div class="flex items-center justify-between gap-2 mb-2">
                  <div class="flex items-center gap-2">
                    <span class="w-6 h-6 rounded-lg bg-amber-100 text-amber-600 flex items-center justify-center text-xs font-bold">3</span>
                    <h4 class="text-xs font-bold text-slate-800 uppercase tracking-wide">Work Experience (Kinh nghiệm)</h4>
                  </div>
                  <i x-show="hrAgent.isAnalyzingCv" class="fa-solid fa-spinner fa-spin text-xs text-orange-500"></i>
                </div>
                <p class="text-xs text-slate-600 leading-relaxed whitespace-pre-line flex-1" x-text="hrAgent.cvStructured.experience"></p>
              </div>

              <div class="p-3.5 rounded-xl bg-slate-50 border border-slate-200/80 flex flex-col">
                <div class="flex items-center justify-between gap-2 mb-2">
                  <div class="flex items-center gap-2">
                    <span class="w-6 h-6 rounded-lg bg-emerald-100 text-emerald-600 flex items-center justify-center text-xs font-bold">4</span>
                    <h4 class="text-xs font-bold text-slate-800 uppercase tracking-wide">Skills (Kỹ năng)</h4>
                  </div>
                  <i x-show="hrAgent.isAnalyzingCv" class="fa-solid fa-spinner fa-spin text-xs text-orange-500"></i>
                </div>
                <p class="text-xs text-slate-600 leading-relaxed whitespace-pre-line flex-1" x-text="hrAgent.cvStructured.skills"></p>
              </div>
            </div>

            <div x-show="hrAgent.cvRawText" class="border border-slate-200 rounded-xl overflow-hidden">
              <button
                type="button"
                @click="hrAgent.showRawCv = !hrAgent.showRawCv"
                class="w-full px-3.5 py-2 bg-slate-50 hover:bg-slate-100 flex items-center justify-between text-xs font-semibold text-slate-600 cursor-pointer"
              >
                <span><i class="fa-solid fa-align-left mr-1.5 text-slate-400"></i>Xem văn bản thô trích xuất từ PDF (<span x-text="hrAgent.cvRawText.length"></span> ký tự)</span>
                <i class="fa-solid" :class="hrAgent.showRawCv ? 'fa-chevron-up' : 'fa-chevron-down'"></i>
              </button>
              <div x-show="hrAgent.showRawCv" class="p-3 bg-white text-[11px] text-slate-500 max-h-32 overflow-y-auto whitespace-pre-line border-t border-slate-100" x-text="hrAgent.cvRawText"></div>
            </div>
          </div>
        </div>
      </div>

      <!-- PHÒNG HỌP AI AGENTS (MS. LUCY & MS. ROSY - TỐI ĐA 5 LƯỢT) -->
      <div class="bg-white rounded-2xl border border-slate-200 shadow-sm overflow-hidden">
        <div class="p-4 sm:p-5 border-b border-slate-100 bg-gradient-to-r from-slate-900 via-slate-800 to-slate-900 text-white flex flex-col md:flex-row md:items-center justify-between gap-4">
          <div class="flex items-start sm:items-center gap-3.5">
            <div class="w-12 h-12 rounded-2xl bg-orange-500/20 border border-orange-400/40 text-orange-400 flex items-center justify-center text-xl shrink-0">
              <i class="fa-solid fa-comments"></i>
            </div>
            <div>
              <div class="flex flex-wrap items-center gap-2">
                <h3 class="text-base font-bold">Phòng họp Hội đồng AI Tuyển dụng (Ms. Lucy × Ms. Rosy)</h3>
                <span class="px-2.5 py-0.5 rounded-full text-xs font-bold bg-orange-500 text-white">
                  Giới hạn tối đa 5 lượt (Tiết kiệm Token)
                </span>
              </div>
              <p class="text-xs text-slate-300 mt-0.5">
                Hai AI Agent tự động tranh luận đánh giá CV vừa đọc và chốt điểm <strong>ASK (Attitude 100%)</strong> + <strong>4 Nhóm động lực</strong> ở Lượt 5/5.
              </p>
            </div>
          </div>

          <div class="flex flex-wrap items-center gap-2.5">
            <div class="px-3.5 py-2 rounded-xl bg-white/10 border border-white/15 text-xs font-bold flex items-center gap-2">
              <span class="text-slate-300">Tiến độ họp:</span>
              <span class="text-orange-400 text-sm" x-text="`Lượt ${hrAgent.meetingCurrentTurn}/${hrAgent.meetingMaxTurns}`"></span>
            </div>

            <button
              type="button"
              @click="hrAgent.startAiMeetingRoom()"
              :disabled="hrAgent.isMeetingRunning || !hrAgent.cvRawText"
              class="inline-flex items-center gap-2 px-4 py-2.5 rounded-xl bg-orange-500 hover:bg-orange-600 disabled:opacity-50 text-white text-xs font-bold shadow-lg shadow-orange-500/25 transition cursor-pointer"
            >
              <i class="fa-solid" :class="hrAgent.isMeetingRunning ? 'fa-spinner fa-spin' : 'fa-gavel'"></i>
              <span x-text="hrAgent.isMeetingRunning ? `Đang họp Lượt ${hrAgent.meetingCurrentTurn}/5...` : 'Mở phòng họp đánh giá CV'"></span>
            </button>

            <button
              type="button"
              @click="hrAgent.openInterviewModal()"
              class="inline-flex items-center gap-2 px-4 py-2.5 rounded-xl bg-emerald-500 hover:bg-emerald-600 text-white text-xs font-bold shadow-lg shadow-emerald-500/20 transition cursor-pointer"
            >
              <i class="fa-solid fa-calendar-check"></i>
              <span>Xếp lịch phỏng vấn & Gửi thông báo</span>
            </button>
          </div>
        </div>

        <div class="bg-slate-100 h-1.5 w-full">
          <div
            class="bg-orange-500 h-1.5 transition-all duration-500"
            :style="`width: ${(hrAgent.meetingCurrentTurn / hrAgent.meetingMaxTurns) * 100}%`"
          ></div>
        </div>

        <div class="p-4 sm:p-6">
          <div x-show="hrAgent.meetingTurns.length === 0 && !hrAgent.isMeetingRunning" class="text-center py-8 px-4 bg-slate-50 rounded-2xl border border-dashed border-slate-200">
            <div class="w-12 h-12 rounded-2xl bg-orange-100 text-orange-500 flex items-center justify-center mx-auto mb-3 text-lg">
              <i class="fa-solid fa-people-arrows"></i>
            </div>
            <h4 class="text-sm font-bold text-slate-800">Phòng họp AI đang sẵn sàng</h4>
            <p class="text-xs text-slate-500 max-w-lg mx-auto mt-1">
              Hãy tải lên file <strong>CV.pdf</strong> (hoặc chọn <strong>CV Mẫu 1 / CV Mẫu 2</strong> ở khung Ms. Lucy phía trên), sau đó bấm <strong>"Mở phòng họp đánh giá CV"</strong> để xem Ms. Lucy và Ms. Rosy thảo luận 5 lượt.
            </p>
          </div>

          <div x-show="hrAgent.meetingTurns.length > 0" class="space-y-4">
            <template x-for="turn in hrAgent.meetingTurns" :key="turn.turnNumber">
              <div
                class="p-4 rounded-2xl border transition"
                :class="turn.speaker === 'Ms. Lucy'
                  ? 'bg-slate-50 border-slate-200 mr-0 sm:mr-10'
                  : (turn.turnNumber === 5 ? 'bg-orange-50/70 border-orange-300 ml-0 sm:ml-10 shadow-sm' : 'bg-white border-orange-200 ml-0 sm:ml-10')"
              >
                <div class="flex flex-wrap items-center justify-between gap-2 mb-2">
                  <div class="flex items-center gap-2">
                    <span
                      class="w-7 h-7 rounded-xl flex items-center justify-center text-xs font-bold text-white"
                      :class="turn.speaker === 'Ms. Lucy' ? 'bg-slate-800' : 'bg-orange-500'"
                    >
                      <i class="fa-solid" :class="turn.speaker === 'Ms. Lucy' ? 'fa-magnifying-glass-chart' : 'fa-user-tie'"></i>
                    </span>
                    <span class="text-xs font-bold text-slate-900" x-text="turn.speaker"></span>
                    <span class="text-[11px] text-slate-500" x-text="turn.roleTitle"></span>
                  </div>
                  <span
                    class="px-2.5 py-0.5 rounded-full text-[11px] font-extrabold"
                    :class="turn.turnNumber === 5 ? 'bg-orange-500 text-white' : 'bg-slate-200 text-slate-700'"
                    x-text="`Lượt ${turn.turnNumber}/5${turn.turnNumber === 5 ? ' — CHỐT KẾT QUẢ' : ''}`"
                  ></span>
                </div>
                <div class="text-xs text-slate-700 leading-relaxed whitespace-pre-line" x-text="turn.content"></div>
              </div>
            </template>
          </div>

          <!-- BẢNG CHỐT KẾT QUẢ ASK & 4 NHÓM ĐỘNG LỰC (SAU LƯỢT 5/5) -->
          <div x-show="hrAgent.meetingFinalSummary" x-cloak class="mt-6 p-5 rounded-2xl bg-gradient-to-br from-slate-900 to-slate-800 text-white border border-slate-700 shadow-lg">
            <div class="flex flex-col sm:flex-row sm:items-center justify-between gap-3 pb-4 border-b border-slate-700">
              <div>
                <span class="text-[11px] font-bold uppercase tracking-wider text-orange-400">Biên bản chốt đánh giá • Ms. Rosy HR Admin</span>
                <h4 class="text-base font-extrabold mt-0.5" x-text="`Kết quả sàng lọc: ${hrAgent.meetingFinalSummary?.candidateName || 'Ứng viên'}`"></h4>
              </div>
              <div class="flex items-center gap-2">
                <span
                  class="px-3.5 py-1.5 rounded-xl text-xs font-extrabold uppercase tracking-wide"
                  :class="hrAgent.meetingFinalSummary?.passed
                    ? 'bg-emerald-500/20 text-emerald-300 border border-emerald-400/40'
                    : 'bg-rose-500/20 text-rose-300 border border-rose-400/40'"
                  x-text="hrAgent.meetingFinalSummary?.verdictBadge"
                ></span>
              </div>
            </div>

            <div class="grid grid-cols-1 md:grid-cols-12 gap-5 mt-4">
              <div class="md:col-span-7 bg-white/5 rounded-xl p-4 border border-white/10 space-y-3">
                <div class="flex items-center justify-between">
                  <span class="text-xs font-bold text-orange-300 uppercase">1. Chấm điểm mô hình ASK</span>
                  <span class="text-[11px] text-slate-400">Chuẩn: A=100% | S=50-80% | K=50-80%</span>
                </div>

                <div>
                  <div class="flex justify-between text-xs mb-1">
                    <span class="font-semibold">A — Attitude (Thái độ • Bắt buộc 100%)</span>
                    <span
                      class="font-bold"
                      :class="(hrAgent.meetingFinalSummary?.ask?.attitude || 0) >= 100 ? 'text-emerald-400' : 'text-rose-400'"
                      x-text="`${hrAgent.meetingFinalSummary?.ask?.attitude || 0}%`"
                    ></span>
                  </div>
                  <div class="w-full h-2 bg-slate-700 rounded-full overflow-hidden">
                    <div
                      class="h-2 rounded-full transition-all duration-500"
                      :class="(hrAgent.meetingFinalSummary?.ask?.attitude || 0) >= 100 ? 'bg-emerald-400' : 'bg-rose-500'"
                      :style="`width: ${hrAgent.meetingFinalSummary?.ask?.attitude || 0}%`"
                    ></div>
                  </div>
                </div>

                <div>
                  <div class="flex justify-between text-xs mb-1">
                    <span class="font-semibold">S — Skill (Kỹ năng • Mục tiêu 50-80%)</span>
                    <span class="font-bold text-sky-400" x-text="`${hrAgent.meetingFinalSummary?.ask?.skill || 0}%`"></span>
                  </div>
                  <div class="w-full h-2 bg-slate-700 rounded-full overflow-hidden">
                    <div
                      class="bg-sky-400 h-2 rounded-full transition-all duration-500"
                      :style="`width: ${hrAgent.meetingFinalSummary?.ask?.skill || 0}%`"
                    ></div>
                  </div>
                </div>

                <div>
                  <div class="flex justify-between text-xs mb-1">
                    <span class="font-semibold">K — Knowledge (Kiến thức • Mục tiêu 50-80%)</span>
                    <span class="font-bold text-amber-400" x-text="`${hrAgent.meetingFinalSummary?.ask?.knowledge || 0}%`"></span>
                  </div>
                  <div class="w-full h-2 bg-slate-700 rounded-full overflow-hidden">
                    <div
                      class="bg-amber-400 h-2 rounded-full transition-all duration-500"
                      :style="`width: ${hrAgent.meetingFinalSummary?.ask?.knowledge || 0}%`"
                    ></div>
                  </div>
                </div>
              </div>

              <div class="md:col-span-5 bg-white/5 rounded-xl p-4 border border-white/10 flex flex-col justify-between">
                <div>
                  <span class="text-xs font-bold text-orange-300 uppercase">2. Phân loại 4 Nhóm Động Lực</span>
                  <div class="mt-2.5 p-3 rounded-xl border"
                    :class="[2, 3].includes(hrAgent.meetingFinalSummary?.motivationGroup)
                      ? 'bg-emerald-500/15 border-emerald-400/30 text-emerald-200'
                      : 'bg-rose-500/15 border-rose-400/30 text-rose-200'"
                  >
                    <p class="text-xs font-extrabold" x-text="hrAgent.meetingFinalSummary?.motivationLabel"></p>
                    <p class="text-[11px] mt-1 opacity-90 leading-relaxed" x-text="hrAgent.meetingFinalSummary?.motivationNote"></p>
                  </div>
                </div>

                <div class="mt-3 pt-2.5 border-t border-white/10 text-[11px] text-slate-300 flex items-center justify-between">
                  <span>Nhóm 1 & 4: Cảnh báo loại</span>
                  <span>Nhóm 2 & 3: Ưu tiên nhận</span>
                </div>
              </div>
            </div>
          </div>
        </div>
      </div>
    </section>

    <!-- FUNCTION 3: DATA HỒ SƠ NHÂN SỰ, PHÂN CA & DASHBOARD COL / KPIS -->
    <section x-show="hrAgent.activeTab === 'employees'" x-cloak class="space-y-6">
      <div class="grid grid-cols-1 sm:grid-cols-2 lg:grid-cols-4 gap-4">
        <div class="bg-white p-5 rounded-2xl border border-slate-200 shadow-sm">
          <div class="flex items-center justify-between">
            <span class="text-xs font-semibold text-slate-500 uppercase">Tổng nhân sự hiện tại</span>
            <div class="w-9 h-9 rounded-xl bg-orange-50 text-orange-500 flex items-center justify-center">
              <i class="fa-solid fa-users"></i>
            </div>
          </div>
          <div class="mt-3 flex items-baseline gap-2">
            <span class="text-2xl font-extrabold text-slate-900" x-text="hrAgent.employees.length + ' người'"></span>
            <span class="text-xs font-medium text-emerald-600 bg-emerald-50 px-2 py-0.5 rounded-full">Đủ định biên</span>
          </div>
          <p class="text-[11px] text-slate-400 mt-1.5">7 Toàn thời gian • 1 PetShip Bán thời gian</p>
        </div>

        <div class="bg-white p-5 rounded-2xl border border-slate-200 shadow-sm">
          <div class="flex items-center justify-between">
            <span class="text-xs font-semibold text-slate-500 uppercase">Quỹ lương cơ bản năm</span>
            <div class="w-9 h-9 rounded-xl bg-blue-50 text-blue-600 flex items-center justify-center">
              <i class="fa-solid fa-sack-dollar"></i>
            </div>
          </div>
          <div class="mt-3 flex items-baseline gap-2">
            <span class="text-2xl font-extrabold text-slate-900" x-text="hrAgent.annualBaseSalaryMillion + ' triệu/năm'"></span>
          </div>
          <p class="text-[11px] text-slate-500 mt-1.5 font-medium">
            = <span class="text-orange-600 font-bold" x-text="hrAgent.monthlyBaseSalaryMillion + ' triệu/tháng'"></span> (Chưa gồm thưởng KPI)
          </p>
        </div>

        <div class="bg-white p-5 rounded-2xl border border-slate-200 shadow-sm">
          <div class="flex items-center justify-between">
            <span class="text-xs font-semibold text-slate-500 uppercase">Ngân sách tuyển dự phòng</span>
            <div class="w-9 h-9 rounded-xl bg-amber-50 text-amber-600 flex items-center justify-center">
              <i class="fa-solid fa-piggy-bank"></i>
            </div>
          </div>
          <div class="mt-3 flex items-baseline gap-2">
            <span class="text-2xl font-extrabold text-slate-900" x-text="hrAgent.formatCurrency(hrAgent.recruitmentReserveBudget)"></span>
          </div>
          <p class="text-[11px] text-slate-400 mt-1.5">Phổ thông 2-5tr • Senior 5-7tr • Mgr 20-30tr</p>
        </div>

        <div class="bg-white p-5 rounded-2xl border border-slate-200 shadow-sm">
          <div class="flex items-center justify-between">
            <span class="text-xs font-semibold text-slate-500 uppercase">Chỉ số KPI trung bình</span>
            <div class="w-9 h-9 rounded-xl bg-emerald-50 text-emerald-600 flex items-center justify-center">
              <i class="fa-solid fa-chart-line"></i>
            </div>
          </div>
          <div class="mt-3 flex items-baseline gap-2">
            <span class="text-2xl font-extrabold text-slate-900" x-text="hrAgent.averageKpi + '%'"></span>
            <span class="text-xs font-semibold text-emerald-600">Đạt chuẩn vận hành</span>
          </div>
          <p class="text-[11px] text-slate-400 mt-1.5">
            Tổng quỹ thực chi tháng: <b class="text-slate-700" x-text="hrAgent.formatCurrency(hrAgent.totalMonthlyPayroll)"></b>
          </p>
        </div>
      </div>

      <div class="bg-white rounded-2xl border border-slate-200 shadow-sm overflow-hidden">
        <div class="p-4 sm:p-5 border-b border-slate-100 flex flex-col sm:flex-row sm:items-center justify-between gap-3">
          <div>
            <h3 class="text-base font-bold text-slate-900">Hồ sơ 8 Nhân sự PetCare360 & Bảng Phân Ca Trực Tuyến</h3>
            <p class="text-xs text-slate-500 mt-0.5">
              Bấm trực tiếp vào các nút <strong>Sáng / Chiều / Tối</strong> và <strong>T2 – CN</strong> để bật/tắt ca làm việc. Số ngày công tự động đồng bộ từ <strong>Function 6</strong>.
            </p>
          </div>
          <div class="flex items-center gap-2 text-xs">
            <span class="inline-flex items-center gap-1 px-2.5 py-1 rounded-lg bg-orange-50 text-orange-700 font-semibold border border-orange-200">
              <i class="fa-solid fa-building"></i> 88 Nguyễn Thị Minh Khai, Q.1
            </span>
          </div>
        </div>

        <div class="overflow-x-auto">
          <table class="w-full text-left border-collapse">
            <thead>
              <tr class="bg-slate-50 border-b border-slate-200 text-[11px] font-bold text-slate-500 uppercase tracking-wider">
                <th class="py-3 px-4">Nhân sự & Vị trí</th>
                <th class="py-3 px-3">Lương cơ bản</th>
                <th class="py-3 px-3 text-center">Ngày công (F6)</th>
                <th class="py-3 px-3">Thưởng KPI (F5)</th>
                <th class="py-3 px-3">Tổng thu nhập</th>
                <th class="py-3 px-4">Phân ca (Sáng / Chiều / Tối)</th>
                <th class="py-3 px-4">Lịch ngày trong tuần (T2 - CN)</th>
              </tr>
            </thead>
            <tbody class="divide-y divide-slate-100 text-xs">
              <template x-for="emp in hrAgent.employees" :key="emp.id">
                <tr class="hover:bg-slate-50/80 transition">
                  <td class="py-3.5 px-4">
                    <div class="flex items-center gap-2.5">
                      <div class="w-8 h-8 rounded-xl bg-orange-100 text-orange-700 font-bold flex items-center justify-center shrink-0" x-text="emp.avatar"></div>
                      <div>
                        <p class="font-bold text-slate-900" x-text="emp.name"></p>
                        <p class="text-[11px] text-slate-500" x-text="emp.role"></p>
                      </div>
                    </div>
                  </td>

                  <td class="py-3.5 px-3 font-semibold text-slate-700 whitespace-nowrap" x-text="hrAgent.formatCurrency(emp.baseSalary)"></td>

                  <td class="py-3.5 px-3 text-center whitespace-nowrap">
                    <span class="inline-flex items-center gap-1 px-2.5 py-1 rounded-lg bg-sky-50 text-sky-700 font-bold border border-sky-200">
                      <span x-text="emp.workDays"></span>/<span x-text="emp.standardDays"></span>
                    </span>
                  </td>

                  <td class="py-3.5 px-3 font-semibold text-emerald-600 whitespace-nowrap" x-text="'+' + hrAgent.formatCurrency(hrAgent.calculateEmpBonus(emp))"></td>

                  <td class="py-3.5 px-3 font-extrabold text-orange-600 whitespace-nowrap" x-text="hrAgent.formatCurrency(hrAgent.calculateEmpTotalIncome(emp))"></td>

                  <td class="py-3.5 px-4 whitespace-nowrap">
                    <div class="flex items-center gap-1">
                      <template x-for="shiftName in ['Sáng', 'Chiều', 'Tối']" :key="shiftName">
                        <button
                          type="button"
                          @click="hrAgent.toggleEmployeeShift(emp.id, shiftName)"
                          :class="emp.shifts.includes(shiftName)
                            ? 'bg-orange-500 text-white border-orange-500 shadow-xs'
                            : 'bg-white text-slate-400 border-slate-200 hover:border-orange-300'"
                          class="px-2 py-1 rounded-lg text-[11px] font-bold border transition cursor-pointer"
                          x-text="shiftName"
                        ></button>
                      </template>
                    </div>
                  </td>

                  <td class="py-3.5 px-4 whitespace-nowrap">
                    <div class="flex items-center gap-1">
                      <template x-for="day in ['T2', 'T3', 'T4', 'T5', 'T6', 'T7', 'CN']" :key="day">
                        <button
                          type="button"
                          @click="hrAgent.toggleEmployeeDay(emp.id, day)"
                          :class="emp.days.includes(day)
                            ? 'bg-slate-800 text-white border-slate-800'
                            : 'bg-slate-50 text-slate-400 border-slate-200 hover:border-slate-400'"
                          class="w-6 h-6 rounded-md text-[10px] font-bold border flex items-center justify-center transition cursor-pointer"
                          x-text="day"
                        ></button>
                      </template>
                    </div>
                  </td>
                </tr>
              </template>
            </tbody>
          </table>
        </div>
      </div>
    </section>

    <!-- FUNCTION 4: ĐÀO TẠO (TRAINING ON-JOB & TẬP TRUNG 3 YẾU TỐ) -->
    <section x-show="hrAgent.activeTab === 'training'" x-cloak class="space-y-6">
      <div class="grid grid-cols-1 lg:grid-cols-12 gap-6">
        <!-- 1. ĐÀO TẠO ON-JOB: SOP & VIDEO E-LEARNING (7 Columns) -->
        <div class="lg:col-span-7 bg-white rounded-2xl border border-slate-200 shadow-sm p-5 space-y-4">
          <div class="flex items-center justify-between border-b border-slate-100 pb-3.5">
            <div>
              <span class="text-[11px] font-bold uppercase text-orange-500">Đào tạo On-Job tại cơ sở</span>
              <h3 class="text-base font-bold text-slate-900">Thư viện SOP & Video Hướng dẫn E-Learning</h3>
            </div>
            <span class="px-2.5 py-1 rounded-xl bg-slate-100 text-slate-600 text-xs font-semibold">
              4 Học phần bắt buộc
            </span>
          </div>

          <div class="grid grid-cols-1 sm:grid-cols-2 gap-4">
            <template x-for="sop in hrAgent.sopModules" :key="sop.id">
              <div class="p-4 rounded-2xl border border-slate-200 hover:border-orange-300 bg-slate-50/50 hover:bg-white transition flex flex-col justify-between group">
                <div>
                  <div class="flex items-center justify-between gap-2 mb-2.5">
                    <span class="px-2.5 py-0.5 rounded-full text-[10px] font-bold bg-orange-100 text-orange-700" x-text="sop.category"></span>
                    <span class="text-[11px] text-slate-400 font-medium"><i class="fa-regular fa-clock mr-1"></i><span x-text="sop.duration"></span></span>
                  </div>
                  <h4 class="text-sm font-bold text-slate-900 group-hover:text-orange-600 transition" x-text="sop.title"></h4>
                  <p class="text-xs text-slate-500 mt-1.5 leading-relaxed" x-text="sop.summary"></p>
                </div>

                <div class="mt-4 pt-3 border-t border-slate-100 flex items-center justify-between">
                  <span class="text-[11px] font-semibold text-emerald-600">
                    <i class="fa-solid fa-circle-check mr-1"></i><span x-text="sop.completedCount + '/8 NV hoàn thành'"></span>
                  </span>
                  <button
                    type="button"
                    @click="hrAgent.openSopViewer(sop)"
                    class="px-3 py-1.5 rounded-xl bg-slate-900 hover:bg-orange-500 text-white text-xs font-semibold transition cursor-pointer"
                  >
                    <i class="fa-solid fa-play mr-1"></i>Học & Xem SOP
                  </button>
                </div>
              </div>
            </template>
          </div>
        </div>

        <!-- 2. ĐÀO TẠO TẬP TRUNG (CHU KỲ 1 THÁNG / 3 THÁNG - BẮT BUỘC TIME, LOCATION, TOPIC) (5 Columns) -->
        <div class="lg:col-span-5 bg-white rounded-2xl border border-slate-200 shadow-sm p-5 flex flex-col justify-between">
          <div>
            <div class="border-b border-slate-100 pb-3.5 mb-4 flex flex-wrap items-start justify-between gap-2">
              <div>
                <span class="text-[11px] font-bold uppercase text-orange-500">Đào tạo Tập trung Định kỳ</span>
                <h3 class="text-base font-bold text-slate-900">Lên lịch Training & Gửi thông báo tự động</h3>
                <p class="text-xs text-slate-500 mt-0.5">Bắt buộc kiểm tra đủ 3 yếu tố: <strong>Time – Location – Topic</strong></p>
              </div>
              <div class="flex items-center gap-1.5">
                <button
                  type="button"
                  @click="hrAgent.clearTrainingForm()"
                  class="px-2.5 py-1 rounded-lg text-[11px] font-bold bg-rose-50 hover:bg-rose-100 text-rose-600 border border-rose-200 transition cursor-pointer"
                  title="Xóa trống cả 3 ô Time, Location, Topic để kiểm thử cảnh báo"
                >
                  <i class="fa-solid fa-eraser mr-1"></i>Xóa trắng 3 ô để test
                </button>
                <button
                  type="button"
                  @click="hrAgent.fillSampleTrainingForm()"
                  class="px-2 py-1 rounded-lg text-[11px] font-semibold bg-slate-100 hover:bg-slate-200 text-slate-600 transition cursor-pointer"
                  title="Điền nhanh dữ liệu mẫu"
                >
                  Điền mẫu
                </button>
              </div>
            </div>

            <div class="grid grid-cols-3 gap-2 mb-4">
              <div
                class="p-2 rounded-xl border text-center text-[11px] font-bold transition"
                :class="hrAgent.trainingForm.time ? 'bg-emerald-50 border-emerald-200 text-emerald-700' : 'bg-rose-50 border-rose-200 text-rose-600'"
              >
                <i class="fa-solid mr-1" :class="hrAgent.trainingForm.time ? 'fa-circle-check' : 'fa-circle-xmark'"></i>
                1. Time
              </div>
              <div
                class="p-2 rounded-xl border text-center text-[11px] font-bold transition"
                :class="hrAgent.trainingForm.location.trim() ? 'bg-emerald-50 border-emerald-200 text-emerald-700' : 'bg-rose-50 border-rose-200 text-rose-600'"
              >
                <i class="fa-solid mr-1" :class="hrAgent.trainingForm.location.trim() ? 'fa-circle-check' : 'fa-circle-xmark'"></i>
                2. Location
              </div>
              <div
                class="p-2 rounded-xl border text-center text-[11px] font-bold transition"
                :class="hrAgent.trainingForm.topic.trim() ? 'bg-emerald-50 border-emerald-200 text-emerald-700' : 'bg-rose-50 border-rose-200 text-rose-600'"
              >
                <i class="fa-solid mr-1" :class="hrAgent.trainingForm.topic.trim() ? 'fa-circle-check' : 'fa-circle-xmark'"></i>
                3. Topic
              </div>
            </div>

            <form @submit.prevent="hrAgent.createTrainingSession()" class="space-y-3" novalidate>
              <div>
                <label class="block text-xs font-semibold text-slate-700 mb-1">Chu kỳ đào tạo</label>
                <div class="grid grid-cols-2 gap-2">
                  <button
                    type="button"
                    @click="hrAgent.trainingForm.cycle = 'Chu kỳ 1 tháng'"
                    :class="hrAgent.trainingForm.cycle === 'Chu kỳ 1 tháng' ? 'bg-orange-500 text-white border-orange-500' : 'bg-slate-50 text-slate-600 border-slate-200'"
                    class="py-2 rounded-xl text-xs font-bold border transition cursor-pointer"
                  >
                    Chu kỳ 1 tháng
                  </button>
                  <button
                    type="button"
                    @click="hrAgent.trainingForm.cycle = 'Chu kỳ 3 tháng'"
                    :class="hrAgent.trainingForm.cycle === 'Chu kỳ 3 tháng' ? 'bg-orange-500 text-white border-orange-500' : 'bg-slate-50 text-slate-600 border-slate-200'"
                    class="py-2 rounded-xl text-xs font-bold border transition cursor-pointer"
                  >
                    Chu kỳ 3 tháng
                  </button>
                </div>
              </div>

              <div>
                <label class="block text-xs font-semibold text-slate-700 mb-1">
                  1. Time (Thời gian tổ chức) <span class="text-rose-500">*</span>
                </label>
                <input
                  type="datetime-local"
                  x-model="hrAgent.trainingForm.time"
                  @input="hrAgent.trainingErrors.time = false"
                  @change="hrAgent.trainingErrors.time = false"
                  :class="hrAgent.trainingErrors.time
                    ? 'border-rose-500 ring-2 ring-rose-500/25 bg-rose-50/40'
                    : 'border-slate-200 bg-slate-50 focus:ring-2 focus:ring-orange-500/30 focus:border-orange-500'"
                  class="w-full px-3 py-2 text-xs border rounded-xl focus:outline-none transition"
                />
                <p x-show="hrAgent.trainingErrors.time" class="text-[11px] font-semibold text-rose-600 mt-1">
                  <i class="fa-solid fa-circle-exclamation mr-1"></i>Thiếu yếu tố Time (Thời gian tổ chức).
                </p>
              </div>

              <div>
                <label class="block text-xs font-semibold text-slate-700 mb-1">
                  2. Location (Địa điểm) <span class="text-rose-500">*</span>
                </label>
                <input
                  type="text"
                  x-model="hrAgent.trainingForm.location"
                  @input="hrAgent.trainingErrors.location = false"
                  placeholder="VD: Phòng họp Tầng 2 — 88 Nguyễn Thị Minh Khai, Q.1"
                  :class="hrAgent.trainingErrors.location
                    ? 'border-rose-500 ring-2 ring-rose-500/25 bg-rose-50/40'
                    : 'border-slate-200 bg-slate-50 focus:ring-2 focus:ring-orange-500/30 focus:border-orange-500'"
                  class="w-full px-3 py-2 text-xs border rounded-xl focus:outline-none transition"
                />
                <p x-show="hrAgent.trainingErrors.location" class="text-[11px] font-semibold text-rose-600 mt-1">
                  <i class="fa-solid fa-circle-exclamation mr-1"></i>Thiếu yếu tố Location (Địa điểm đào tạo).
                </p>
              </div>

              <div>
                <label class="block text-xs font-semibold text-slate-700 mb-1">
                  3. Topic (Chủ đề đào tạo) <span class="text-rose-500">*</span>
                </label>
                <input
                  type="text"
                  x-model="hrAgent.trainingForm.topic"
                  @input="hrAgent.trainingErrors.topic = false"
                  placeholder="VD: Nâng cao kỹ năng Grooming Poodle & Xử lý khiếu nại"
                  :class="hrAgent.trainingErrors.topic
                    ? 'border-rose-500 ring-2 ring-rose-500/25 bg-rose-50/40'
                    : 'border-slate-200 bg-slate-50 focus:ring-2 focus:ring-orange-500/30 focus:border-orange-500'"
                  class="w-full px-3 py-2 text-xs border rounded-xl focus:outline-none transition"
                />
                <p x-show="hrAgent.trainingErrors.topic" class="text-[11px] font-semibold text-rose-600 mt-1">
                  <i class="fa-solid fa-circle-exclamation mr-1"></i>Thiếu yếu tố Topic (Chủ đề đào tạo).
                </p>
              </div>

              <button
                type="submit"
                class="w-full py-2.5 rounded-xl bg-orange-500 hover:bg-orange-600 text-white text-xs font-bold shadow-sm transition cursor-pointer"
              >
                <i class="fa-solid fa-paper-plane mr-1.5"></i>Xác thực 3 yếu tố & Gửi thông báo Training
              </button>
            </form>
          </div>
        </div>
      </div>

      <div class="bg-white rounded-2xl border border-slate-200 shadow-sm p-5">
        <h3 class="text-sm font-bold text-slate-900 mb-3">Lịch Đào tạo Tập trung đã phát hành thông báo</h3>
        <div class="grid grid-cols-1 md:grid-cols-2 gap-4">
          <template x-for="session in hrAgent.trainingSessions" :key="session.id">
            <div class="p-4 rounded-2xl bg-slate-50 border border-slate-200 flex flex-col justify-between">
              <div>
                <div class="flex items-center justify-between gap-2 mb-2">
                  <span class="px-2.5 py-0.5 rounded-full text-[11px] font-bold bg-orange-100 text-orange-700" x-text="session.cycle"></span>
                  <span class="text-[11px] font-semibold text-emerald-600"><i class="fa-solid fa-check-double mr-1"></i>Đã gửi thông báo 8/8 NV</span>
                </div>
                <p class="text-sm font-bold text-slate-900">Topic: <span x-text="session.topic"></span></p>
                <div class="mt-2 space-y-1 text-xs text-slate-600">
                  <p><i class="fa-regular fa-calendar text-orange-500 w-4"></i> <b>Time:</b> <span x-text="session.timeFormatted"></span></p>
                  <p><i class="fa-solid fa-location-dot text-orange-500 w-4"></i> <b>Location:</b> <span x-text="session.location"></span></p>
                </div>
              </div>
              <div class="mt-3 pt-2.5 border-t border-slate-200/70 flex justify-end">
                <button
                  type="button"
                  @click="hrAgent.copyText(session.announcementText, 'Đã sao chép thông báo lịch Training!')"
                  class="text-xs font-semibold text-orange-600 hover:text-orange-700 cursor-pointer"
                >
                  <i class="fa-regular fa-copy mr-1"></i>Sao chép mẫu thông báo Zalo/Email
                </button>
              </div>
            </div>
          </template>
        </div>
      </div>
    </section>

    <!-- FUNCTION 5: KHUYẾN KHÍCH & ĐỘNG VIÊN (THƯỞNG KPI & TEAMBUILDING) -->
    <section x-show="hrAgent.activeTab === 'incentives'" x-cloak class="space-y-6">
      <div class="bg-white rounded-2xl border border-slate-200 shadow-sm overflow-hidden">
        <div class="p-4 sm:p-5 border-b border-slate-100 flex flex-col sm:flex-row sm:items-center justify-between gap-2">
          <div>
            <span class="text-[11px] font-bold uppercase text-orange-500">Cơ chế đãi ngộ & Hiệu suất</span>
            <h3 class="text-base font-bold text-slate-900">Bảng Tính Thưởng KPI Theo Bộ Phận (Tự động cộng vào Lương F3)</h3>
          </div>
          <div class="text-xs text-slate-500 bg-slate-50 px-3 py-1.5 rounded-xl border border-slate-200">
            Tổng quỹ thưởng tháng này: <strong class="text-emerald-600" x-text="hrAgent.formatCurrency(hrAgent.totalMonthlyBonus)"></strong>
          </div>
        </div>

        <div class="overflow-x-auto">
          <table class="w-full text-left border-collapse">
            <thead>
              <tr class="bg-slate-50 border-b border-slate-200 text-[11px] font-bold text-slate-500 uppercase">
                <th class="py-3 px-4">Nhân sự & Nhóm KPI</th>
                <th class="py-3 px-4">Chỉ số đo lường hiệu suất (Điều chỉnh trực tiếp)</th>
                <th class="py-3 px-3 text-center">Điểm KPI</th>
                <th class="py-3 px-3">Tiền thưởng KPI</th>
                <th class="py-3 px-4">Tổng thu nhập (Lương + Thưởng)</th>
              </tr>
            </thead>
            <tbody class="divide-y divide-slate-100 text-xs">
              <template x-for="emp in hrAgent.employees" :key="emp.id">
                <tr class="hover:bg-slate-50/70">
                  <td class="py-3.5 px-4">
                    <p class="font-bold text-slate-900" x-text="emp.name"></p>
                    <span
                      class="inline-block mt-0.5 px-2 py-0.5 rounded-md text-[10px] font-bold"
                      :class="emp.kpiGroup === 'sales' ? 'bg-blue-50 text-blue-700' : 'bg-orange-50 text-orange-700'"
                      x-text="emp.kpiGroup === 'sales' ? 'Nhóm Sale/CSKH/Đơn hàng' : 'Nhóm Grooming/Hotel (CSAT)'"
                    ></span>
                  </td>

                  <td class="py-3.5 px-4">
                    <template x-if="emp.kpiGroup === 'sales'">
                      <div class="flex flex-wrap items-center gap-3">
                        <label class="flex items-center gap-1.5">
                          <span class="text-slate-500">Số đơn đạt:</span>
                          <input
                            type="number"
                            min="0"
                            max="500"
                            x-model.number="emp.kpiOrders"
                            @input="hrAgent.recalculateEmpKpi(emp)"
                            class="w-16 px-2 py-1 border border-slate-200 rounded-lg text-xs font-bold text-slate-800"
                          />
                        </label>
                        <label class="flex items-center gap-1.5">
                          <span class="text-slate-500">Bán chéo (triệu đ):</span>
                          <input
                            type="number"
                            min="0"
                            max="200"
                            step="0.5"
                            x-model.number="emp.kpiCrossSellMillion"
                            @input="hrAgent.recalculateEmpKpi(emp)"
                            class="w-16 px-2 py-1 border border-slate-200 rounded-lg text-xs font-bold text-slate-800"
                          />
                        </label>
                      </div>
                    </template>

                    <template x-if="emp.kpiGroup === 'service'">
                      <div class="flex flex-wrap items-center gap-3">
                        <label class="flex items-center gap-2">
                          <span class="text-slate-500">Điểm hài lòng khách (CSAT):</span>
                          <input
                            type="range"
                            min="3.5"
                            max="5.0"
                            step="0.1"
                            x-model.number="emp.kpiCsat"
                            @input="hrAgent.recalculateEmpKpi(emp)"
                            class="w-24 accent-orange-500 cursor-pointer"
                          />
                          <span class="px-2 py-0.5 rounded-md bg-amber-50 text-amber-700 font-extrabold border border-amber-200">
                            <span x-text="Number(emp.kpiCsat).toFixed(1)"></span> ★
                          </span>
                        </label>
                        <label class="flex items-center gap-1.5">
                          <span class="text-slate-500">Ca/Phòng chuẩn:</span>
                          <input
                            type="number"
                            min="0"
                            max="300"
                            x-model.number="emp.kpiCompletedTasks"
                            @input="hrAgent.recalculateEmpKpi(emp)"
                            class="w-16 px-2 py-1 border border-slate-200 rounded-lg text-xs font-bold text-slate-800"
                          />
                        </label>
                      </div>
                    </template>
                  </td>

                  <td class="py-3.5 px-3 text-center whitespace-nowrap">
                    <div class="inline-flex flex-col items-center gap-1">
                      <div class="inline-flex items-center justify-center gap-1">
                        <input
                          type="number"
                          min="0"
                          max="120"
                          step="1"
                          x-model.number="emp.kpiScore"
                          @input="hrAgent.onManualKpiInput(emp)"
                          :class="Number(emp.kpiScore) > 100
                            ? 'bg-emerald-50 border-emerald-400 text-emerald-700 ring-2 ring-emerald-500/20'
                            : 'bg-slate-100 border-slate-200 text-slate-800'"
                          class="w-16 px-2 py-1 rounded-lg border text-center text-xs font-extrabold focus:outline-none focus:border-orange-500 transition"
                          title="Nhập trực tiếp Điểm KPI (từ 0% đến tối đa 120%)"
                        />
                        <span class="text-xs font-bold" :class="Number(emp.kpiScore) > 100 ? 'text-emerald-600' : 'text-slate-600'">%</span>
                      </div>
                      <span
                        x-show="Number(emp.kpiScore) > 100"
                        class="px-1.5 py-0.5 rounded bg-emerald-100 text-emerald-700 text-[10px] font-bold"
                      >
                        Vượt KPI (x1.5)
                      </span>
                    </div>
                  </td>

                  <td class="py-3.5 px-3 font-bold text-emerald-600 whitespace-nowrap" x-text="'+' + hrAgent.formatCurrency(hrAgent.calculateEmpBonus(emp))"></td>

                  <td class="py-3.5 px-4 font-extrabold text-slate-900 whitespace-nowrap" x-text="hrAgent.formatCurrency(hrAgent.calculateEmpTotalIncome(emp))"></td>
                </tr>
              </template>
            </tbody>
          </table>
        </div>
      </div>

      <div class="grid grid-cols-1 lg:grid-cols-12 gap-6">
        <div class="lg:col-span-5 bg-white rounded-2xl border border-slate-200 shadow-sm p-5 space-y-4">
          <div class="flex items-center justify-between">
            <div>
              <span class="text-[11px] font-bold uppercase text-orange-500">Văn hóa doanh nghiệp</span>
              <h3 class="text-base font-bold text-slate-900">Trợ lý Ms. Rosy Gợi ý Teambuilding</h3>
            </div>
            <div class="w-10 h-10 rounded-xl bg-orange-50 text-orange-500 flex items-center justify-center">
              <i class="fa-solid fa-sparkles"></i>
            </div>
          </div>

          <p class="text-xs text-slate-500 leading-relaxed">
            Nhờ Ms. Rosy thiết kế các hoạt động gắn kết thực tế, chi phí hợp lý cho team 8 nhân sự yêu thú cưng tại Quận 1 — tránh các trò chơi vận động nhàm chán, hình thức.
          </p>

          <button
            type="button"
            @click="hrAgent.askRosyForTeambuilding()"
            :disabled="hrAgent.isGeneratingTeambuilding"
            class="w-full py-2.5 px-4 rounded-xl bg-orange-500 hover:bg-orange-600 disabled:opacity-60 text-white text-xs font-bold shadow-sm transition flex items-center justify-center gap-2 cursor-pointer"
          >
            <i class="fa-solid" :class="hrAgent.isGeneratingTeambuilding ? 'fa-spinner fa-spin' : 'fa-wand-magic-sparkles'"></i>
            <span x-text="hrAgent.isGeneratingTeambuilding ? 'Ms. Rosy đang sáng tạo ý tưởng...' : 'Nhờ Ms. Rosy gợi ý hoạt động gắn kết thực tế'"></span>
          </button>

          <div class="space-y-2.5 pt-1">
            <template x-for="(idea, i) in hrAgent.teambuildingSuggestions" :key="i">
              <div class="p-3.5 rounded-xl bg-orange-50/60 border border-orange-200/80">
                <div class="flex items-start justify-between gap-2">
                  <h4 class="text-xs font-bold text-slate-900" x-text="idea.title"></h4>
                  <button
                    type="button"
                    @click="hrAgent.adoptTeambuildingIdea(idea)"
                    class="px-2 py-1 rounded-lg bg-white hover:bg-orange-500 text-orange-600 hover:text-white border border-orange-200 text-[10px] font-bold shrink-0 transition cursor-pointer"
                  >
                    + Chọn đưa vào lịch
                  </button>
                </div>
                <p class="text-[11px] text-slate-600 mt-1 leading-relaxed" x-text="idea.description"></p>
                <p class="text-[10px] font-semibold text-orange-700 mt-1.5" x-text="'Ngân sách dự kiến: ' + idea.budget"></p>
              </div>
            </template>
          </div>
        </div>

        <div class="lg:col-span-7 bg-white rounded-2xl border border-slate-200 shadow-sm p-5">
          <div class="flex items-center justify-between border-b border-slate-100 pb-3.5 mb-4">
            <div>
              <h3 class="text-base font-bold text-slate-900">Kế hoạch Teambuilding & Động viên Tinh thần PetCare360</h3>
              <p class="text-xs text-slate-500">Các hoạt động gắn kết đội ngũ đã được duyệt triển khai</p>
            </div>
            <span class="px-2.5 py-1 rounded-xl bg-emerald-50 text-emerald-700 text-xs font-bold" x-text="hrAgent.teambuildingPlans.length + ' hoạt động'"></span>
          </div>

          <div class="space-y-3">
            <template x-for="plan in hrAgent.teambuildingPlans" :key="plan.id">
              <div class="p-4 rounded-2xl bg-slate-50 border border-slate-200 flex flex-col sm:flex-row sm:items-center justify-between gap-3">
                <div>
                  <div class="flex items-center gap-2">
                    <span class="px-2 py-0.5 rounded-md text-[10px] font-bold bg-orange-100 text-orange-700" x-text="plan.date"></span>
                    <h4 class="text-sm font-bold text-slate-900" x-text="plan.title"></h4>
                  </div>
                  <p class="text-xs text-slate-600 mt-1" x-text="plan.description"></p>
                  <p class="text-[11px] font-semibold text-slate-500 mt-1">
                    <i class="fa-solid fa-wallet text-orange-500 mr-1"></i>Ngân sách: <span class="text-slate-800" x-text="plan.budget"></span>
                  </p>
                </div>
                <span class="px-3 py-1 rounded-full text-[11px] font-bold bg-emerald-100 text-emerald-700 self-start sm:self-center shrink-0">
                  Sẵn sàng tổ chức
                </span>
              </div>
            </template>
          </div>
        </div>
      </div>
    </section>

    <!-- FUNCTION 6: CHẤM CÔNG TRỰC TUYẾN 1 CHẠM (KHÔNG MÁY VÂN TAY) -->
    <section x-show="hrAgent.activeTab === 'attendance'" x-cloak class="space-y-6">
      <div class="grid grid-cols-1 lg:grid-cols-12 gap-6">
        <div class="lg:col-span-5 bg-white rounded-2xl border border-slate-200 shadow-sm p-5 space-y-5">
          <div class="flex items-center justify-between border-b border-slate-100 pb-4">
            <div>
              <span class="text-[11px] font-bold uppercase text-orange-500">Web Check-in / Check-out</span>
              <h3 class="text-base font-bold text-slate-900">Chấm công Trực tuyến 1 Chạm</h3>
              <p class="text-xs text-slate-500">Không dùng máy vân tay • Tự động cộng công vào F3</p>
            </div>
            <div class="text-right">
              <div class="text-lg font-extrabold text-slate-900 font-mono" x-text="hrAgent.liveClockTime"></div>
              <div class="text-[11px] text-slate-500" x-text="hrAgent.liveClockDate"></div>
            </div>
          </div>

          <div>
            <label class="block text-xs font-bold text-slate-700 mb-1.5">1. Chọn tên nhân sự của bạn</label>
            <select
              x-model.number="hrAgent.selectedAttendanceEmpId"
              class="w-full px-3.5 py-2.5 text-xs font-semibold bg-slate-50 border border-slate-200 rounded-xl focus:outline-none focus:ring-2 focus:ring-orange-500/30 focus:border-orange-500 cursor-pointer"
            >
              <template x-for="emp in hrAgent.employees" :key="emp.id">
                <option :value="emp.id" x-text="`${emp.name} — ${emp.role}`"></option>
              </template>
            </select>
          </div>

          <div>
            <label class="block text-xs font-bold text-slate-700 mb-1.5">2. Ca làm việc hôm nay</label>
            <div class="grid grid-cols-3 gap-2">
              <button
                type="button"
                @click="hrAgent.selectedAttendanceShift = 'Sáng (08:00)'"
                :class="hrAgent.selectedAttendanceShift === 'Sáng (08:00)' ? 'bg-orange-500 text-white border-orange-500' : 'bg-slate-50 text-slate-600 border-slate-200'"
                class="py-2 px-2 rounded-xl text-xs font-bold border transition cursor-pointer"
              >
                Ca Sáng (08:00)
              </button>
              <button
                type="button"
                @click="hrAgent.selectedAttendanceShift = 'Chiều (13:00)'"
                :class="hrAgent.selectedAttendanceShift === 'Chiều (13:00)' ? 'bg-orange-500 text-white border-orange-500' : 'bg-slate-50 text-slate-600 border-slate-200'"
                class="py-2 px-2 rounded-xl text-xs font-bold border transition cursor-pointer"
              >
                Ca Chiều (13:00)
              </button>
              <button
                type="button"
                @click="hrAgent.selectedAttendanceShift = 'Tối (18:00)'"
                :class="hrAgent.selectedAttendanceShift === 'Tối (18:00)' ? 'bg-orange-500 text-white border-orange-500' : 'bg-slate-50 text-slate-600 border-slate-200'"
                class="py-2 px-2 rounded-xl text-xs font-bold border transition cursor-pointer"
              >
                Ca Tối (18:00)
              </button>
            </div>
          </div>

          <div class="p-3 rounded-xl bg-slate-50 border border-slate-200 flex items-center justify-between text-xs">
            <span class="text-slate-600 font-medium">Chế độ kiểm tra trạng thái:</span>
            <select
              x-model="hrAgent.attendanceDemoMode"
              class="px-2.5 py-1 rounded-lg bg-white border border-slate-200 text-xs font-semibold text-slate-700 cursor-pointer"
            >
              <option value="realtime">Theo giờ thực tế hiện tại</option>
              <option value="ontime">Mô phỏng: Đúng giờ</option>
              <option value="late">Mô phỏng: Đi trễ (+15 phút)</option>
            </select>
          </div>

          <div class="grid grid-cols-2 gap-3 pt-1">
            <button
              type="button"
              @click="hrAgent.handleAttendanceAction('checkin')"
              class="py-3.5 px-4 rounded-2xl bg-emerald-500 hover:bg-emerald-600 active:scale-[0.99] text-white font-bold text-sm shadow-md shadow-emerald-500/20 flex flex-col items-center justify-center gap-1 transition cursor-pointer"
            >
              <i class="fa-solid fa-right-to-bracket text-lg"></i>
              <span>CHECK-IN VÀO CA</span>
            </button>

            <button
              type="button"
              @click="hrAgent.handleAttendanceAction('checkout')"
              class="py-3.5 px-4 rounded-2xl bg-slate-800 hover:bg-slate-900 active:scale-[0.99] text-white font-bold text-sm shadow-md flex flex-col items-center justify-center gap-1 transition cursor-pointer"
            >
              <i class="fa-solid fa-right-from-bracket text-lg text-orange-400"></i>
              <span>CHECK-OUT TAN CA</span>
            </button>
          </div>
        </div>

        <div class="lg:col-span-7 bg-white rounded-2xl border border-slate-200 shadow-sm p-5 flex flex-col">
          <div class="flex flex-wrap items-center justify-between gap-2 border-b border-slate-100 pb-3.5 mb-4">
            <div>
              <h3 class="text-base font-bold text-slate-900">Nhật ký Chấm công Trực tuyến & Đồng bộ Ngày công</h3>
              <p class="text-xs text-slate-500">Mỗi lượt Check-in hợp lệ tự động cộng +1 ngày công vào Bảng lương Function 3</p>
            </div>
            <span class="px-3 py-1 rounded-full text-xs font-bold bg-orange-50 text-orange-600 border border-orange-200">
              Đã chấm công: <span x-text="hrAgent.todayCheckedInCount"></span>/8 NV
            </span>
          </div>

          <div class="grid grid-cols-2 sm:grid-cols-4 gap-2.5 mb-5">
            <template x-for="emp in hrAgent.employees" :key="emp.id">
              <div
                class="p-2.5 rounded-xl border text-xs transition"
                :class="emp.checkedInToday
                  ? 'bg-emerald-50/70 border-emerald-200'
                  : 'bg-slate-50 border-slate-200'"
              >
                <div class="flex items-center justify-between mb-1">
                  <span class="font-bold text-slate-800 truncate" x-text="emp.name.split(' ').slice(-2).join(' ')"></span>
                  <span
                    class="w-2 h-2 rounded-full shrink-0"
                    :class="emp.checkedInToday ? 'bg-emerald-500' : 'bg-slate-300'"
                  ></span>
                </div>
                <div class="flex items-center justify-between text-[10px]">
                  <span :class="emp.checkedInToday ? 'text-emerald-700 font-semibold' : 'text-slate-400'" x-text="emp.checkedInToday ? 'Đã Check-in' : 'Chưa vào ca'"></span>
                  <span class="font-bold text-slate-700" x-text="emp.workDays + ' công'"></span>
                </div>
              </div>
            </template>
          </div>

          <div class="overflow-x-auto flex-1">
            <table class="w-full text-left border-collapse">
              <thead>
                <tr class="bg-slate-50 border-b border-slate-200 text-[11px] font-bold text-slate-500 uppercase">
                  <th class="py-2.5 px-3">Nhân viên</th>
                  <th class="py-2.5 px-3">Loại</th>
                  <th class="py-2.5 px-3">Ca làm</th>
                  <th class="py-2.5 px-3">Thời gian thực</th>
                  <th class="py-2.5 px-3">Trạng thái</th>
                </tr>
              </thead>
              <tbody class="divide-y divide-slate-100 text-xs">
                <template x-for="log in hrAgent.attendanceLogs" :key="log.id">
                  <tr class="hover:bg-slate-50">
                    <td class="py-2.5 px-3 font-bold text-slate-800" x-text="log.empName"></td>
                    <td class="py-2.5 px-3">
                      <span
                        class="px-2 py-0.5 rounded-md text-[10px] font-bold uppercase"
                        :class="log.type === 'checkin' ? 'bg-emerald-100 text-emerald-700' : 'bg-slate-200 text-slate-700'"
                        x-text="log.type === 'checkin' ? 'Check-in' : 'Check-out'"
                      ></span>
                    </td>
                    <td class="py-2.5 px-3 text-slate-600" x-text="log.shift"></td>
                    <td class="py-2.5 px-3 font-mono text-slate-700" x-text="log.timestamp"></td>
                    <td class="py-2.5 px-3">
                      <span
                        class="inline-flex items-center gap-1 px-2 py-0.5 rounded-full text-[11px] font-bold"
                        :class="log.status === 'Đúng giờ'
                          ? 'bg-emerald-50 text-emerald-700 border border-emerald-200'
                          : (log.status === 'Đi trễ' ? 'bg-rose-50 text-rose-700 border border-rose-200' : 'bg-blue-50 text-blue-700 border border-blue-200')"
                        x-text="log.status"
                      ></span>
                    </td>
                  </tr>
                </template>
              </tbody>
            </table>
          </div>
        </div>
      </div>
    </section>
  </div>

  <!-- MODAL 1: XẾP LỊCH PHỎNG VẤN & GỬI THÔNG BÁO (FUNCTION 1 & 2) -->
  <div
    x-show="hrAgent.showInterviewModal"
    x-cloak
    class="fixed inset-0 z-50 flex items-center justify-center p-4 bg-slate-900/60 backdrop-blur-xs"
  >
    <div
      @click.outside="hrAgent.showInterviewModal = false"
      class="bg-white rounded-2xl border border-slate-200 shadow-2xl max-w-2xl w-full overflow-hidden"
    >
      <div class="p-4 sm:p-5 border-b border-slate-100 flex items-center justify-between bg-orange-50/60">
        <div class="flex items-center gap-2.5">
          <div class="w-9 h-9 rounded-xl bg-orange-500 text-white flex items-center justify-center">
            <i class="fa-solid fa-calendar-plus"></i>
          </div>
          <div>
            <h3 class="text-sm font-bold text-slate-900">Xếp lịch Phỏng vấn & Soạn thông báo tự động</h3>
            <p class="text-xs text-slate-500">Hội đồng: Ms. Rosy (HR) + Trưởng bộ phận chuyên môn</p>
          </div>
        </div>
        <button type="button" @click="hrAgent.showInterviewModal = false" class="text-slate-400 hover:text-slate-600 p-1.5 cursor-pointer">
          <i class="fa-solid fa-xmark text-base"></i>
        </button>
      </div>

      <div class="p-5 space-y-4 max-h-[80vh] overflow-y-auto">
        <div class="grid grid-cols-1 sm:grid-cols-2 gap-3">
          <div>
            <label class="block text-xs font-semibold text-slate-700 mb-1">Tên ứng viên</label>
            <input
              type="text"
              x-model="hrAgent.interviewForm.candidateName"
              @input="hrAgent.updateInterviewTemplate()"
              class="w-full px-3 py-2 text-xs bg-slate-50 border border-slate-200 rounded-xl"
            />
          </div>
          <div>
            <label class="block text-xs font-semibold text-slate-700 mb-1">Vị trí ứng tuyển</label>
            <input
              type="text"
              x-model="hrAgent.interviewForm.position"
              @input="hrAgent.updateInterviewTemplate()"
              class="w-full px-3 py-2 text-xs bg-slate-50 border border-slate-200 rounded-xl"
            />
          </div>
          <div>
            <label class="block text-xs font-semibold text-slate-700 mb-1">Ngày & Giờ phỏng vấn</label>
            <input
              type="datetime-local"
              x-model="hrAgent.interviewForm.datetime"
              @change="hrAgent.updateInterviewTemplate()"
              class="w-full px-3 py-2 text-xs bg-slate-50 border border-slate-200 rounded-xl"
            />
          </div>
          <div>
            <label class="block text-xs font-semibold text-slate-700 mb-1">Trưởng bộ phận tham gia cùng HR</label>
            <select
              x-model="hrAgent.interviewForm.departmentLead"
              @change="hrAgent.updateInterviewTemplate()"
              class="w-full px-3 py-2 text-xs bg-slate-50 border border-slate-200 rounded-xl cursor-pointer"
            >
              <option value="Anh Nguyễn Hoàng Nam (Trưởng nhóm Grooming)">Anh Nguyễn Hoàng Nam (Trưởng nhóm Grooming)</option>
              <option value="Anh Đặng Quốc Bảo (Giám sát Pet Hotel 40 phòng)">Anh Đặng Quốc Bảo (Giám sát Pet Hotel 40 phòng)</option>
              <option value="Chị Lê Ngọc Ánh (Trưởng nhóm Marketing & CSKH)">Chị Lê Ngọc Ánh (Trưởng nhóm Marketing & CSKH)</option>
              <option value="Anh Trần Minh Quân (CEO PetCare360)">Anh Trần Minh Quân (CEO PetCare360)</option>
            </select>
          </div>
        </div>

        <div>
          <div class="flex items-center justify-between mb-1.5">
            <label class="text-xs font-bold text-slate-700">Nội dung Email / SMS mời phỏng vấn (Tự động tạo)</label>
            <button
              type="button"
              @click="hrAgent.copyText(hrAgent.interviewForm.messagePreview, 'Đã sao chép nội dung thư mời phỏng vấn!')"
              class="text-xs font-semibold text-orange-600 hover:text-orange-700 cursor-pointer"
            >
              <i class="fa-regular fa-copy mr-1"></i>Sao chép nội dung
            </button>
          </div>
          <textarea
            rows="8"
            x-model="hrAgent.interviewForm.messagePreview"
            class="w-full p-3 text-xs bg-slate-50 border border-slate-200 rounded-xl leading-relaxed text-slate-700 focus:outline-none focus:border-orange-500"
          ></textarea>
        </div>
      </div>

      <div class="p-4 border-t border-slate-100 bg-slate-50 flex items-center justify-end gap-2">
        <button
          type="button"
          @click="hrAgent.showInterviewModal = false"
          class="px-4 py-2 rounded-xl text-xs font-semibold text-slate-600 hover:bg-slate-200 transition cursor-pointer"
        >
          Đóng
        </button>
        <button
          type="button"
          @click="hrAgent.confirmSendInterview()"
          class="px-4 py-2 rounded-xl text-xs font-bold bg-emerald-500 hover:bg-emerald-600 text-white shadow-sm transition cursor-pointer"
        >
          <i class="fa-solid fa-paper-plane mr-1.5"></i>Xác nhận xếp lịch & Gửi thông báo
        </button>
      </div>
    </div>
  </div>

  <!-- MODAL 2: XEM CHI TIẾT SOP & VIDEO E-LEARNING (FUNCTION 4) -->
  <div
    x-show="hrAgent.activeSopModal"
    x-cloak
    class="fixed inset-0 z-50 flex items-center justify-center p-4 bg-slate-900/60 backdrop-blur-xs"
  >
    <div
      @click.outside="hrAgent.closeSopViewer()"
      class="bg-white rounded-2xl border border-slate-200 shadow-2xl max-w-2xl w-full overflow-hidden flex flex-col max-h-[92vh]"
    >
      <div class="p-4 border-b border-slate-100 flex items-center justify-between bg-slate-900 text-white shrink-0">
        <div class="flex items-center gap-2.5">
          <span class="px-2 py-0.5 rounded-md text-[10px] font-bold bg-orange-500 text-white" x-text="hrAgent.activeSopModal?.category"></span>
          <h3 class="text-sm font-bold" x-text="hrAgent.activeSopModal?.title"></h3>
        </div>
        <button type="button" @click="hrAgent.closeSopViewer()" class="text-slate-400 hover:text-white p-1 cursor-pointer">
          <i class="fa-solid fa-xmark"></i>
        </button>
      </div>

      <div class="p-5 space-y-4 overflow-y-auto">
        <div class="space-y-2.5">
          <div class="aspect-video w-full rounded-2xl overflow-hidden bg-slate-950 border border-slate-800 shadow-md relative">
            <template x-if="hrAgent.sopPlayerMode === 'canvas'">
              <div class="w-full h-full relative select-none">
                <canvas
                  id="sopLectureCanvas"
                  width="960"
                  height="540"
                  @click="hrAgent.toggleSopCanvasPlay()"
                  class="w-full h-full block cursor-pointer"
                  title="Bấm để Phát / Tạm dừng bài giảng"
                ></canvas>
              </div>
            </template>

            <template x-if="hrAgent.sopPlayerMode === 'youtube'">
              <iframe
                class="w-full h-full"
                :src="hrAgent.activeSopModal?.youtubeEmbedUrl || ''"
                :title="hrAgent.activeSopModal?.videoTitle || 'Video đào tạo SOP PetCare360'"
                frameborder="0"
                referrerpolicy="strict-origin-when-cross-origin"
                allow="accelerometer; autoplay; clipboard-write; encrypted-media; gyroscope; picture-in-picture; web-share"
                allowfullscreen
              ></iframe>
            </template>
          </div>

          <div
            x-show="hrAgent.sopPlayerMode === 'canvas'"
            class="p-3 rounded-xl bg-slate-900 text-white border border-slate-800 space-y-2.5"
          >
            <div class="px-3 py-2 rounded-lg bg-white/5 border border-white/10 flex items-start gap-2 text-xs">
              <span class="px-2 py-0.5 rounded bg-orange-500 text-white font-bold text-[10px] shrink-0 mt-0.5" x-text="`BƯỚC ${hrAgent.currentSopStepIndex + 1}/${(hrAgent.activeSopModal?.steps || []).length}`"></span>
              <p class="text-slate-100 leading-relaxed" x-text="(hrAgent.activeSopModal?.steps || [])[hrAgent.currentSopStepIndex] || ''"></p>
            </div>

            <div class="flex items-center gap-3">
              <button
                type="button"
                @click="hrAgent.toggleSopCanvasPlay()"
                class="w-8 h-8 rounded-lg bg-orange-500 hover:bg-orange-600 text-white flex items-center justify-center shrink-0 transition cursor-pointer"
                :title="hrAgent.sopIsPlaying ? 'Tạm dừng' : 'Phát tiếp'"
              >
                <i class="fa-solid text-xs" :class="hrAgent.sopIsPlaying ? 'fa-pause' : 'fa-play'"></i>
              </button>

              <button
                type="button"
                @click="hrAgent.restartSopCanvas()"
                class="w-8 h-8 rounded-lg bg-white/10 hover:bg-white/20 text-slate-200 flex items-center justify-center shrink-0 transition cursor-pointer"
                title="Phát lại từ 00:00"
              >
                <i class="fa-solid fa-rotate-left text-xs"></i>
              </button>

              <div
                @click="hrAgent.seekSopCanvas($event)"
                class="flex-1 h-2.5 bg-slate-700 rounded-full overflow-hidden cursor-pointer relative group"
                title="Bấm vào thanh tiến trình để tua thời gian"
              >
                <div
                  class="h-full bg-gradient-to-r from-orange-500 to-amber-400 rounded-full transition-all duration-75"
                  :style="`width: ${Math.min(100, (hrAgent.sopElapsedSeconds / hrAgent.sopTotalDuration) * 100)}%`"
                ></div>
              </div>

              <span class="text-xs font-mono font-bold text-slate-300 shrink-0">
                <span x-text="hrAgent.formatSopTime(hrAgent.sopElapsedSeconds)"></span>
                <span class="text-slate-500"> / </span>
                <span x-text="hrAgent.formatSopTime(hrAgent.sopTotalDuration)"></span>
              </span>
            </div>
          </div>

          <div class="p-3 rounded-xl bg-slate-50 border border-slate-200 flex flex-col gap-2">
            <div class="flex flex-col sm:flex-row sm:items-center gap-2">
              <label for="sopYoutubeUrlInput" class="text-xs font-bold text-slate-700 whitespace-nowrap shrink-0">
                <i class="fa-brands fa-youtube text-rose-600 mr-1"></i>Đổi link YouTube đào tạo:
              </label>
              <div class="flex-1 flex flex-wrap items-center gap-2">
                <input
                  id="sopYoutubeUrlInput"
                  type="text"
                  x-model="hrAgent.sopYoutubeInput"
                  @keydown.enter.prevent="hrAgent.updateSopYoutubeUrl()"
                  placeholder="Dán link YouTube thật tại đây..."
                  class="flex-1 min-w-[180px] px-3 py-1.5 text-xs bg-white border border-slate-200 rounded-lg focus:outline-none focus:ring-2 focus:ring-orange-500/30 focus:border-orange-500 text-slate-700"
                />
                <button
                  type="button"
                  @click="hrAgent.updateSopYoutubeUrl()"
                  class="px-3 py-1.5 rounded-lg bg-orange-500 hover:bg-orange-600 text-white text-xs font-bold shrink-0 transition cursor-pointer"
                >
                  Phát video
                </button>
                <button
                  type="button"
                  @click="hrAgent.toggleSopPlayerMode()"
                  :class="hrAgent.sopPlayerMode === 'youtube'
                    ? 'bg-emerald-600 hover:bg-emerald-700 text-white border-emerald-600'
                    : 'bg-slate-800 hover:bg-slate-900 text-white border-slate-800'"
                  class="px-3 py-1.5 rounded-lg border text-xs font-bold shrink-0 transition cursor-pointer inline-flex items-center gap-1.5"
                >
                  <i class="fa-solid" :class="hrAgent.sopPlayerMode === 'youtube' ? 'fa-chalkboard-user' : 'fa-brands fa-youtube'"></i>
                  <span x-text="hrAgent.sopPlayerMode === 'youtube' ? 'Về Bài giảng Hoạt họa Canvas' : 'Trình phát YouTube'"></span>
                </button>
              </div>
            </div>
            <p class="text-[11px] text-slate-500 flex items-center justify-between">
              <span>
                Chế độ đang phát:
                <strong class="text-slate-700" x-text="hrAgent.sopPlayerMode === 'canvas' ? 'Bài giảng Hoạt họa E-Learning Nội bộ (HTML5 Canvas 16:9)' : 'Trình phát YouTube (https://www.youtube.com/embed/...)'"></strong>
              </span>
              <span class="hidden sm:inline text-slate-400 font-mono text-[10px]" x-text="hrAgent.sopPlayerMode === 'canvas' ? '100% Offline • Không chặn mạng' : (hrAgent.activeSopModal?.youtubeEmbedUrl || '')"></span>
            </p>
          </div>
        </div>

        <div>
          <h4 class="text-xs font-bold uppercase text-slate-500 mb-2">Các bước thực hành SOP chuẩn bắt buộc:</h4>
          <div class="space-y-2">
            <template x-for="(step, idx) in (hrAgent.activeSopModal?.steps || [])" :key="idx">
              <div class="p-3 rounded-xl bg-slate-50 border border-slate-200 flex items-start gap-2.5 text-xs text-slate-700">
                <span class="w-5 h-5 rounded-full bg-orange-100 text-orange-700 font-bold flex items-center justify-center shrink-0 text-[11px]" x-text="idx + 1"></span>
                <span class="leading-relaxed" x-text="step"></span>
              </div>
            </template>
          </div>
        </div>
      </div>

      <div class="p-4 border-t border-slate-100 bg-slate-50 flex justify-end gap-2 shrink-0">
        <button
          type="button"
          @click="hrAgent.closeSopViewer()"
          class="px-4 py-2 rounded-xl text-xs font-semibold text-slate-600 hover:bg-slate-200 cursor-pointer"
        >
          Đóng
        </button>
        <button
          type="button"
          @click="hrAgent.completeSopModule(hrAgent.activeSopModal.id)"
          class="px-4 py-2 rounded-xl text-xs font-bold bg-emerald-500 hover:bg-emerald-600 text-white cursor-pointer"
        >
          <i class="fa-solid fa-check mr-1"></i>Đánh dấu hoàn thành học phần
        </button>
      </div>
    </div>
  </div>

  <!-- TOAST NOTIFICATIONS -->
  <div class="fixed bottom-4 right-4 z-50 space-y-2 max-w-sm w-full pointer-events-none">
    <template x-for="toast in hrAgent.toasts" :key="toast.id">
      <div
        class="pointer-events-auto p-3.5 rounded-2xl bg-white border shadow-xl flex items-start gap-3 transition"
        :class="toast.type === 'error' ? 'border-rose-200' : (toast.type === 'warning' ? 'border-amber-200' : 'border-emerald-200')"
      >
        <div
          class="w-7 h-7 rounded-xl flex items-center justify-center shrink-0 text-xs"
          :class="toast.type === 'error'
            ? 'bg-rose-100 text-rose-600'
            : (toast.type === 'warning' ? 'bg-amber-100 text-amber-600' : 'bg-emerald-100 text-emerald-600')"
        >
          <i class="fa-solid" :class="toast.type === 'error' ? 'fa-circle-exclamation' : (toast.type === 'warning' ? 'fa-triangle-exclamation' : 'fa-circle-check')"></i>
        </div>
        <div class="flex-1 text-xs">
          <p class="font-bold text-slate-900" x-text="toast.title"></p>
          <p class="text-slate-600 mt-0.5 leading-relaxed" x-text="toast.message"></p>
        </div>
      </div>
    </template>
  </div>
</div>
                        <!-- ==================== HẾT HR AI AGENT MODULE ==================== -->

                        <div class="pt-2 border-t border-slate-200/80"></div>

                        
                        <!-- Top Actions (Mục 1) -->
                        <div class="flex flex-col sm:flex-row sm:items-center justify-between gap-3 bg-white p-4 rounded-2xl border border-slate-200/80 shadow-xs">
                            <div>
                                <h2 class="text-xl font-black text-slate-900 flex items-center gap-2">
                                    <i class="fa-solid fa-id-badge text-purple-600"></i>
                                    <span>Quản lý Nhân sự</span>
                                </h2>
                                <p class="text-xs text-slate-500">Phân ca trực tuyến, toggle lịch làm tuần và quản lý hồ sơ chuyên gia chăm sóc.</p>
                            </div>

                            <div class="flex items-center gap-2">
                                <button @click="openAddStaffModal()" class="px-3.5 py-2 bg-purple-600 hover:bg-purple-700 text-white rounded-xl text-xs font-bold shadow-xs transition flex items-center gap-1.5 cursor-pointer">
                                    <i class="fa-solid fa-user-plus text-xs"></i>
                                    <span>Thêm nhân sự</span>
                                </button>
                                <button @click="openEditStaffModal(staffList[0])" class="px-3 py-2 bg-slate-100 hover:bg-slate-200 text-slate-700 rounded-xl text-xs font-bold border border-slate-200 transition cursor-pointer">
                                    Sửa thông tin
                                </button>
                                <button @click="deleteStaffPrompt()" class="px-3 py-2 bg-rose-50 hover:bg-rose-100 text-rose-600 rounded-xl text-xs font-bold border border-rose-300 transition flex items-center gap-1.5 cursor-pointer">
                                    <i class="fa-solid fa-trash-can text-xs"></i>
                                    <span>Xóa bỏ nhân sự</span>
                                </button>
                            </div>
                        </div>

                        <!-- Bảng Dữ Liệu Nhân Sự (Inline Editable - Mục 2) -->
                        <div class="bg-white rounded-2xl border border-slate-200/80 shadow-xs overflow-hidden">
                            <div class="overflow-x-auto">
                                <table class="w-full text-left text-xs">
                                    <thead class="bg-slate-50 text-slate-500 border-b border-slate-200 uppercase tracking-wider font-bold">
                                        <tr>
                                            <th class="py-3 px-4">Mã nhân sự</th>
                                            <th class="py-3 px-4">Tên</th>
                                            <th class="py-3 px-4 text-center">Công việc</th>
                                            <th class="py-3 px-4">Ca làm (Chọn trực tiếp)</th>
                                            <th class="py-3 px-4">Lịch ca tuần (Bật/Tắt thứ)</th>
                                            <th class="py-3 px-4 text-center">Hồ sơ nhân sự</th>
                                        </tr>
                                    </thead>
                                    <tbody class="divide-y divide-slate-100 font-medium text-slate-700">
                                        <template x-for="st in staffList" :key="st.staffId">
                                            <tr class="hover:bg-slate-50 transition">
                                                <!-- Mã nhân sự -->
                                                <td class="py-4 px-4 font-mono font-bold text-slate-900" x-text="st.staffId"></td>

                                                <!-- Tên -->
                                                <td class="py-4 px-4">
                                                    <div class="font-bold text-slate-900" x-text="st.name"></div>
                                                    <div class="text-[10px] text-slate-400" x-text="st.phone"></div>
                                                </td>

                                                <!-- Công việc (Badge màu khác nhau) -->
                                                <td class="py-4 px-4 text-center">
                                                    <span :class="st.role === 'Chuyên gia chăm sóc' ? 'bg-rose-100 text-rose-800' : (st.role === 'PetShip' ? 'bg-emerald-100 text-emerald-800' : (st.role === 'Nhân viên chăm sóc' ? 'bg-teal-100 text-teal-800' : 'bg-slate-100 text-slate-700'))" class="px-2.5 py-1 rounded-full text-[11px] font-bold" x-text="st.role"></span>
                                                </td>

                                                <!-- Ca làm (Interactive Dropdown inline) -->
                                                <td class="py-4 px-4">
                                                    <select :value="st.shift" @change="updateStaffShift(st, $event.target.value)" class="bg-slate-50 border border-slate-300 rounded-xl px-2.5 py-1.5 text-xs font-bold text-slate-800 focus:outline-none focus:ring-2 focus:ring-purple-200 cursor-pointer">
                                                        <option value="8h-12h">8h-12h (Sáng)</option>
                                                        <option value="12h-17h">12h-17h (Chiều)</option>
                                                        <option value="17h-21h">17h-21h (Tối)</option>
                                                        <option value="21h-8h">21h-8h (Đêm trực)</option>
                                                    </select>
                                                </td>

                                                <!-- Lịch ca tuần (Interactive Badges T2..CN click toggle) -->
                                                <td class="py-4 px-4">
                                                    <div class="flex items-center gap-1.5">
                                                        <template x-for="day in ['T2', 'T3', 'T4', 'T5', 'T6', 'T7', 'CN']" :key="day">
                                                            <button @click="toggleStaffDay(st, day)"
                                                                    :class="isStaffWorkingDay(st, day) ? 'bg-purple-600 text-white font-black shadow-2xs' : 'bg-slate-100 text-slate-400 font-semibold hover:bg-slate-200'"
                                                                    class="w-7 h-7 rounded-lg text-[10px] flex items-center justify-center transition"
                                                                    x-text="day"></button>
                                                        </template>
                                                    </div>
                                                </td>

                                                <!-- Hồ sơ nhân sự -->
                                                <td class="py-4 px-4 text-center">
                                                    <button @click="openStaffProfile(st)" class="px-3 py-1.5 bg-sky-50 hover:bg-sky-100 text-sky-700 border border-sky-300 rounded-xl font-bold transition flex items-center gap-1 mx-auto">
                                                        <i class="fa-solid fa-address-card text-xs"></i>
                                                        <span>Hồ sơ</span>
                                                    </button>
                                                </td>
                                            </tr>
                                        </template>
                                    </tbody>
                                </table>
                            </div>
                        </div>

                    </section>

                    <!-- ======================================================== -->
                    <!-- MODULE 7: QUẢN LÝ KHÁCH HÀNG (CUSTOMER MANAGEMENT) -->
                    <!-- ======================================================== -->
                    <section x-show="activeAdminTab === 'customers'" class="space-y-4 animate-fadeIn">
                        
                        <!-- Header & Filters (Mục 1) -->
                        <div class="flex flex-col sm:flex-row sm:items-center justify-between gap-3 bg-white p-4 rounded-2xl border border-slate-200/80 shadow-xs">
                            <div>
                                <h2 class="text-xl font-black text-slate-900 flex items-center gap-2">
                                    <i class="fa-solid fa-users text-sky-600"></i>
                                    <span>Quản lý Khách hàng</span>
                                </h2>
                                <p class="text-xs text-slate-500">Danh sách khách hàng, hạng thẻ thành viên, mức chi tiêu và lịch sử giao dịch.</p>
                            </div>

                            <div class="flex flex-wrap items-center gap-2">
                                <div class="relative w-56">
                                    <input type="text" x-model="adminCustomerSearch" placeholder="Tìm tên, SĐT, mã KH..." class="w-full bg-slate-50 border border-slate-200 rounded-xl pl-8 pr-3 py-1.5 text-xs focus:outline-none focus:border-sky-500 font-medium">
                                    <i class="fa-solid fa-magnifying-glass absolute left-2.5 top-1/2 -translate-y-1/2 text-slate-400 text-xs"></i>
                                </div>
                                <select x-model="customerTierFilter" class="bg-slate-50 border border-slate-200 rounded-xl px-2.5 py-1.5 text-xs font-bold text-slate-700 focus:outline-none focus:border-sky-500">
                                    <option value="all">Tất cả hạng thành viên</option>
                                    <option value="diamond">Kim Cương</option>
                                    <option value="gold">Vàng</option>
                                    <option value="silver">Bạc</option>
                                    <option value="standard">Tiêu chuẩn</option>
                                </select>
                            </div>
                        </div>

                        <!-- Main Table (Mục 2) -->
                        <div class="bg-white rounded-2xl border border-slate-200/80 shadow-xs overflow-hidden">
                            <div class="overflow-x-auto">
                                <table class="w-full text-left text-xs">
                                    <thead class="bg-slate-50 text-slate-500 border-b border-slate-200 uppercase tracking-wider font-bold">
                                        <tr>
                                            <th class="py-3 px-4">Mã KH</th>
                                            <th class="py-3 px-4">Họ và tên</th>
                                            <th class="py-3 px-4">Liên hệ</th>
                                            <th class="py-3 px-4 text-center">Membership</th>
                                            <th class="py-3 px-4 text-center">Thú cưng</th>
                                            <th class="py-3 px-4 text-right">Tổng chi</th>
                                            <th class="py-3 px-4 text-center">Thao tác 1 (Lịch sử)</th>
                                            <th class="py-3 px-4 text-center">Thao tác 2 (Chat CSKH)</th>
                                        </tr>
                                    </thead>
                                    <tbody class="divide-y divide-slate-100 font-medium text-slate-700">
                                        <template x-for="cust in (filteredAdminCustomersList || adminCustomersList)" :key="cust.customerId || cust.id">
                                            <tr class="hover:bg-slate-50 transition">
                                                <!-- Mã KH -->
                                                <td class="py-3.5 px-4">
                                                    <button @click="openCustomerHistory(cust)" class="font-mono font-bold text-sky-600 hover:underline" x-text="cust.customerId"></button>
                                                </td>

                                                <!-- Họ và tên + Avatar -->
                                                <td class="py-3.5 px-4">
                                                    <div class="flex items-center gap-2.5">
                                                        <img :src="cust.avatar" class="w-8 h-8 rounded-full object-cover border border-slate-200">
                                                        <span class="font-bold text-slate-900" x-text="cust.name"></span>
                                                    </div>
                                                </td>

                                                <!-- Liên hệ -->
                                                <td class="py-3.5 px-4 text-slate-600" x-text="cust.phone"></td>

                                                <!-- Membership (Huy hiệu phân cấp rõ ràng) -->
                                                <td class="py-3.5 px-4 text-center">
                                                    <span :class="getMembershipBadgeClass(cust)" class="inline-flex items-center gap-1.5 px-3 py-1 rounded-full text-xs font-bold tracking-wide shadow-2xs select-none">
                                                        <i class="fa-solid fa-crown text-[10px]"></i>
                                                        <span x-text="getMembershipBadgeText(cust)"></span>
                                                    </span>
                                                </td>

                                                <!-- Thú cưng -->
                                                <td class="py-3.5 px-4 text-center font-bold text-slate-800" x-text="cust.petsCount + ' (' + cust.petsDesc + ')'"></td>

                                                <!-- Tổng chi (Cộng dồn tất cả đơn hàng & dịch vụ hoàn thành) -->
                                                <td class="py-3.5 px-4 text-right font-black text-slate-900 text-sm" x-text="formatCurrency(getCustomerTotalSpent(cust))"></td>

                                                <!-- Thao tác 1: Hồ Sơ Khách Hàng Toàn Diện -->
                                                <td class="py-3.5 px-4 text-center">
                                                    <button @click="openComprehensiveCustomerModal(cust)" class="px-3 py-1.5 bg-sky-50 hover:bg-sky-100 text-sky-700 border border-sky-300 rounded-xl font-bold transition flex items-center gap-1.5 mx-auto cursor-pointer">
                                                        <i class="fa-solid fa-address-book text-xs"></i>
                                                        <span>Lịch sử</span>
                                                    </button>
                                                </td>

                                                <!-- Thao tác 2: Chat CSKH -->
                                                <td class="py-3.5 px-4 text-center">
                                                    <button @click="openCustomerChat(cust)" class="w-8 h-8 rounded-xl bg-sky-50 hover:bg-sky-100 text-sky-600 border border-sky-200 flex items-center justify-center transition mx-auto" title="Nhắn tin trực tiếp">
                                                        <i class="fa-solid fa-message text-xs"></i>
                                                    </button>
                                                </td>
                                            </tr>
                                        </template>
                                    </tbody>
                                </table>
                            </div>
                        </div>

                    </section>

                    <!-- ======================================================== -->
                    <!-- MODULE 8: QUẢN LÝ HỒ SƠ THÚ CƯNG (PET PROFILES) -->
                    <!-- ======================================================== -->
                    <section x-show="activeAdminTab === 'pets'" class="space-y-4 animate-fadeIn">
                        
                        <!-- Top Actions (Mục 1) -->
                        <div class="flex flex-col sm:flex-row sm:items-center justify-between gap-3 bg-white p-4 rounded-2xl border border-slate-200/80 shadow-xs">
                            <div>
                                <h2 class="text-xl font-black text-slate-900 flex items-center gap-2">
                                    <i class="fa-solid fa-paw text-rose-600"></i>
                                    <span>Hồ sơ Thú cưng</span>
                                </h2>
                                <p class="text-xs text-slate-500">Sổ theo dõi sức khỏe chuyên sâu, tiền sử tiêm chủng, dị ứng và khẩu phần ăn.</p>
                            </div>

                            <div class="flex items-center gap-2">
                                <span class="px-3.5 py-2 bg-slate-100 text-slate-600 rounded-xl text-xs font-bold border border-slate-200 flex items-center gap-1.5 select-none">
                                    <i class="fa-solid fa-lock text-slate-400 text-xs"></i>
                                    <span>Chế độ Chỉ Đọc (Dữ liệu khách hàng đồng bộ)</span>
                                </span>
                            </div>
                        </div>

                        <!-- Main Table (Mục 2) -->
                        <div class="bg-white rounded-2xl border border-slate-200/80 shadow-xs overflow-hidden">
                            <div class="overflow-x-auto">
                                <table class="w-full text-left text-xs">
                                    <thead class="bg-slate-50 text-slate-500 border-b border-slate-200 uppercase tracking-wider font-bold">
                                        <tr>
                                            <th class="py-3 px-4">Mã Pet</th>
                                            <th class="py-3 px-4">Tên Thú Cưng</th>
                                            <th class="py-3 px-4">Loài & Giống</th>
                                            <th class="py-3 px-4">Tên Chủ</th>
                                            <th class="py-3 px-4 text-center">Cân nặng</th>
                                            <th class="py-3 px-4 text-center">Tình trạng hiện tại</th>
                                            <th class="py-3 px-4 text-center">Hành động</th>
                                        </tr>
                                    </thead>
                                    <tbody class="divide-y divide-slate-100 font-medium text-slate-700">
                                        <template x-for="pet in adminPetProfilesList" :key="pet.petId">
                                            <tr class="hover:bg-slate-50 transition">
                                                <!-- Mã Pet -->
                                                <td class="py-3.5 px-4 font-mono font-bold text-slate-900" x-text="pet.petId"></td>

                                                <!-- Tên Thú cưng -->
                                                <td class="py-3.5 px-4">
                                                    <div class="flex items-center gap-2.5">
                                                        <img :src="pet.avatar" class="w-8 h-8 rounded-full object-cover border border-slate-200">
                                                        <span class="font-black text-slate-900 text-sm" x-text="pet.name"></span>
                                                    </div>
                                                </td>

                                                <!-- Loài & Giống -->
                                                <td class="py-3.5 px-4 font-semibold text-slate-700" x-text="pet.species + ' - ' + pet.breed"></td>

                                                <!-- Tên Chủ (link click) -->
                                                <td class="py-3.5 px-4">
                                                    <button @click="showToast('Liên hệ chủ: ' + (pet.ownerPhone || '0901 234 567'))" class="font-bold text-sky-600 hover:underline flex items-center gap-1.5" x-text="getPetOwnerName(pet)"></button>
                                                </td>

                                                <!-- Cân nặng -->
                                                <td class="py-3.5 px-4 text-center font-black text-slate-800" x-text="pet.weight"></td>

                                                <!-- Tình trạng hiện tại -->
                                                <td class="py-3.5 px-4 text-center">
                                                    <span :class="pet.status === 'Khỏe mạnh' ? 'bg-emerald-100 text-emerald-800' : (pet.status === 'Đang ốm' ? 'bg-rose-100 text-rose-800' : 'bg-sky-100 text-sky-800')" class="px-2.5 py-0.5 rounded-full text-[10px] font-black" x-text="'[' + pet.status + ']'"></span>
                                                </td>

                                                <!-- Hành động: Sổ Sức Khỏe -->
                                                <td class="py-3.5 px-4 text-center">
                                                    <button @click="openPetHealthBook(pet)" class="px-3 py-1.5 bg-rose-50 hover:bg-rose-100 text-rose-700 border border-rose-300 rounded-xl font-bold transition flex items-center gap-1.5 mx-auto">
                                                        <i class="fa-solid fa-heart-pulse text-xs"></i>
                                                        <span>Sổ Sức Khỏe</span>
                                                    </button>
                                                </td>
                                            </tr>
                                        </template>
                                    </tbody>
                                </table>
                            </div>
                        </div>

                    </section>

                    <!-- ======================================================== -->
                    <!-- MODULE 9: FLOW PETSHIP (ĐIỀU PHỐI VẬN CHUYỂN) -->
                    <!-- ======================================================== -->
                    <section x-show="activeAdminTab === 'petship'" class="space-y-6 animate-fadeIn">
                        
                        <!-- Top Header & Sub-Tabs -->
                        <div class="bg-white p-5 rounded-2xl border border-slate-200/80 shadow-xs space-y-4">
                            <div class="flex flex-col sm:flex-row sm:items-center justify-between gap-3">
                                <div>
                                    <h2 class="text-xl font-black text-slate-900 flex items-center gap-2">
                                        <i class="fa-solid fa-truck-fast text-emerald-600"></i>
                                        <span>Điều phối Vận chuyển PetShip An Toàn</span>
                                    </h2>
                                    <p class="text-xs text-slate-500">Giám sát quy trình đưa đón thú cưng 3 Phase có OTP & ảnh POD xác thực.</p>
                                </div>

                                <!-- Sub-Tabs: Bảng 1 Đơn Hàng / Bảng 2 Đơn Dịch Vụ -->
                                <div class="inline-flex rounded-xl p-1 bg-slate-100 border border-slate-200 text-xs font-bold">
                                    <button @click="activePetShipSubTab = 'service'" :class="activePetShipSubTab === 'service' ? 'bg-emerald-600 text-white shadow-xs' : 'text-slate-600 hover:text-slate-900'" class="px-4 py-2 rounded-lg transition flex items-center gap-2">
                                        <i class="fa-solid fa-paw"></i>
                                        <span>Bảng 2: Đơn Dịch Vụ (Đưa rước Pet)</span>
                                    </button>
                                    <button @click="activePetShipSubTab = 'physical'" :class="activePetShipSubTab === 'physical' ? 'bg-emerald-600 text-white shadow-xs' : 'text-slate-600 hover:text-slate-900'" class="px-4 py-2 rounded-lg transition flex items-center gap-2">
                                        <i class="fa-solid fa-box"></i>
                                        <span>Bảng 1: Đơn Hàng (Sản phẩm vật lý)</span>
                                    </button>
                                </div>
                            </div>
                        </div>

                        <!-- BẢNG 2: ĐƠN DỊCH VỤ (ĐƯA RƯỚC THÚ CƯNG) -->
                        <div x-show="activePetShipSubTab === 'service'" class="bg-white rounded-2xl border border-slate-200/80 shadow-xs overflow-hidden space-y-4">
                            <div class="p-4 border-b border-slate-100 flex items-center justify-between">
                                <h3 class="text-sm font-bold text-slate-900 flex items-center gap-2">
                                    <i class="fa-solid fa-route text-emerald-600"></i>
                                    <span>Danh Sách Đơn Đưa Rước Thú Cưng Đến Cơ Sở & Về Nhà</span>
                                </h3>
                                <span class="text-xs text-slate-400">Tự động gán OTP hai chiều</span>
                            </div>

                            <div class="overflow-x-auto">
                                <table class="w-full text-left text-xs">
                                    <thead class="bg-slate-50 text-slate-500 border-b border-slate-200 uppercase tracking-wider font-bold">
                                        <tr>
                                            <th class="py-3 px-3">Mã DV</th>
                                            <th class="py-3 px-3">Thời gian đặt</th>
                                            <th class="py-3 px-3">Khách & Liên hệ</th>
                                            <th class="py-3 px-3">Thú cưng</th>
                                            <th class="py-3 px-3 text-center">Gói DV</th>
                                            <th class="py-3 px-3">Thời gian</th>
                                            <th class="py-3 px-3 text-right">Tổng tiền & TT</th>
                                            <th class="py-3 px-3 text-center">Trạng thái</th>
                                            <th class="py-3 px-3">PetShip (Điều phối)</th>
                                            <th class="py-3 px-3 text-center">Thao tác</th>
                                        </tr>
                                    </thead>
                                    <tbody class="divide-y divide-slate-100 font-medium text-slate-700">
                                        <template x-for="srv in petShipServiceList" :key="srv.serviceId">
                                            <tr class="hover:bg-slate-50 transition">
                                                <!-- Mã DV -->
                                                <td class="py-3.5 px-3 font-mono font-bold text-teal-600" x-text="srv.serviceId"></td>

                                                <!-- THỜI GIAN ĐẶT -->
                                                <td class="py-3.5 px-3 font-mono text-slate-600 text-[11px]" x-text="srv.orderTime || '29/10/2026 - 15:30'"></td>

                                                <!-- Khách & Liên hệ -->
                                                <td class="py-3.5 px-3">
                                                    <div class="font-bold text-slate-900" x-text="srv.customerName"></div>
                                                    <div class="text-[10px] text-slate-400" x-text="srv.phone"></div>
                                                    <div class="text-[10px] text-slate-500 truncate max-w-xs" x-text="srv.address"></div>
                                                </td>

                                                <!-- Thú cưng -->
                                                <td class="py-3.5 px-3">
                                                    <div class="font-bold text-slate-800" x-text="srv.petName"></div>
                                                    <div class="text-[10px] text-slate-400" x-text="srv.petBreed"></div>
                                                </td>

                                                <!-- Gói DV -->
                                                <td class="py-3.5 px-3 text-center">
                                                    <span class="px-2 py-0.5 rounded-full text-[10px] font-bold bg-pink-100 text-pink-800" x-text="srv.package"></span>
                                                </td>

                                                <!-- Thời gian -->
                                                <td class="py-3.5 px-3 font-semibold text-slate-800" x-text="srv.time"></td>

                                                <!-- Tổng tiền & TT -->
                                                <td class="py-3.5 px-3 text-right">
                                                    <div class="font-black text-slate-900" x-text="formatCurrency(srv.total)"></div>
                                                    <div class="text-[10px] text-slate-400" x-text="srv.payment"></div>
                                                </td>

                                                <!-- CẬP NHẬT TRẠNG THÁI DROPDOWN -->
                                                <td class="py-3.5 px-3 text-center">
                                                    <select :value="srv.shippingStatus || 'Chờ đón'" @change="updatePetShipServiceStatus(srv, $event.target.value)" class="bg-emerald-50 border border-emerald-200 rounded-xl px-2 py-1 text-xs font-bold text-emerald-800 focus:outline-none cursor-pointer">
                                                        <option value="Chờ đón">Chờ đón</option>
                                                        <option value="Đang trên xe">Đang trên xe</option>
                                                        <option value="Đã trả bé">Đã trả bé</option>
                                                    </select>
                                                </td>

                                                <!-- PetShip Dropdown điều phối -->
                                                <td class="py-3.5 px-3">
                                                    <select :value="srv.shipper" @change="assignServiceShipper(srv, $event.target.value)"
                                                            :class="srv.shipper !== 'Không có' ? 'bg-emerald-50 text-emerald-800 border-emerald-300 font-bold' : 'bg-slate-50 text-slate-500 border-slate-200'"
                                                            class="border rounded-xl px-2.5 py-1.5 text-xs focus:outline-none cursor-pointer">
                                                        <template x-for="sp in availableShippers" :key="sp">
                                                            <option :value="sp" x-text="sp"></option>
                                                        </template>
                                                    </select>
                                                </td>

                                                <!-- Chi tiết: Nút Kiểm soát lộ trình -->
                                                <td class="py-3.5 px-3 text-center">
                                                    <button @click="openPetShipControl(srv)" class="px-3 py-1.5 bg-emerald-600 hover:bg-emerald-700 text-white rounded-xl font-bold transition flex items-center gap-1.5 shadow-2xs mx-auto">
                                                        <i class="fa-solid fa-shield-halved text-xs"></i>
                                                        <span>Kiểm soát lộ trình</span>
                                                    </button>
                                                </td>
                                            </tr>
                                        </template>
                                    </tbody>
                                </table>
                            </div>
                        </div>

                        <!-- BẢNG 1: ĐƠN HÀNG (GIAO SẢN PHẨM VẬT LÝ) -->
                        <div x-show="activePetShipSubTab === 'physical'" class="bg-white rounded-2xl border border-slate-200/80 shadow-xs overflow-hidden space-y-4">
                            <div class="p-4 border-b border-slate-100 flex items-center justify-between">
                                <h3 class="text-sm font-bold text-slate-900 flex items-center gap-2">
                                    <i class="fa-solid fa-box text-blue-600"></i>
                                    <span>Danh Sách Đơn Hàng Giao Sản Phẩm Vật Lý</span>
                                </h3>
                            </div>

                            <div class="overflow-x-auto">
                                <table class="w-full text-left text-xs">
                                    <thead class="bg-slate-50 text-slate-500 border-b border-slate-200 uppercase tracking-wider font-bold">
                                        <tr>
                                            <th class="py-3 px-3">Mã đơn hàng</th>
                                            <th class="py-3 px-3">Thời gian đặt</th>
                                            <th class="py-3 px-3">Thông tin sản phẩm</th>
                                            <th class="py-3 px-3">Khách hàng</th>
                                            <th class="py-3 px-3">SĐT & Địa chỉ</th>
                                            <th class="py-3 px-3 text-right">Tổng tiền & TT</th>
                                            <th class="py-3 px-3">Ghi chú</th>
                                            <th class="py-3 px-3 text-center">Cập nhật trạng thái</th>
                                            <th class="py-3 px-3 text-center">Chi tiết</th>
                                        </tr>
                                    </thead>
                                    <tbody class="divide-y divide-slate-100 font-medium text-slate-700">
                                        <template x-for="ord in petShipPhysicalList" :key="ord.orderId">
                                            <tr class="hover:bg-slate-50 transition">
                                                <td class="py-3.5 px-3 font-mono font-bold text-sky-700" x-text="ord.orderId"></td>
                                                <!-- THỜI GIAN ĐẶT -->
                                                <td class="py-3.5 px-3 font-mono text-slate-600 text-[11px]" x-text="ord.orderTime || '29/10/2026 - 14:15'"></td>
                                                <td class="py-3.5 px-3 font-semibold text-slate-800" x-text="ord.products"></td>
                                                <td class="py-3.5 px-3 font-bold text-slate-900" x-text="ord.customerName"></td>
                                                <td class="py-3.5 px-3">
                                                    <div class="text-slate-800 font-semibold" x-text="ord.phone"></div>
                                                    <div class="text-[10px] text-slate-500 truncate max-w-xs" x-text="ord.address"></div>
                                                </td>
                                                <td class="py-3.5 px-3 text-right">
                                                    <div class="font-black text-slate-900" x-text="formatCurrency(ord.total)"></div>
                                                    <div class="text-[10px] text-slate-400" x-text="ord.payment"></div>
                                                </td>
                                                <td class="py-3.5 px-3 text-slate-500 max-w-xs truncate" x-text="ord.notes"></td>
                                                <!-- CẬP NHẬT TRẠNG THÁI -->
                                                <td class="py-3.5 px-3 text-center">
                                                    <select :value="ord.shippingStatus || 'Chờ lấy hàng'" @change="updatePetShipPhysicalStatus(ord, $event.target.value)" class="bg-slate-50 border border-slate-200 rounded-xl px-2 py-1 text-xs font-bold text-slate-800 focus:outline-none cursor-pointer">
                                                        <option value="Chờ lấy hàng">Chờ lấy hàng</option>
                                                        <option value="Đang giao">Đang giao</option>
                                                        <option value="Hoàn thành">Hoàn thành</option>
                                                        <option value="Thất bại">Thất bại</option>
                                                    </select>
                                                </td>
                                                <td class="py-3.5 px-3 text-center">
                                                    <button @click="openAdminOrderDetail({ orderId: ord.orderId, customerName: ord.customerName, customerPhone: ord.phone, total: ord.total, paymentMethod: 'cod', notes: ord.notes, status: 'PROCESSING', address: ord.address })" class="px-3 py-1.5 bg-slate-100 hover:bg-slate-200 text-slate-700 rounded-xl font-bold transition">
                                                        Xem đơn
                                                    </button>
                                                </td>
                                            </tr>
                                        </template>
                                    </tbody>
                                </table>
                            </div>
                        </div>

                    </section>

                </div>
            </main>

        </div>

    </div>
"""
