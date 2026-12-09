JS_HTML = '''<!-- ==================== LOGIC XỬ LÝ DỮ LIỆU & ALPINE.JS STORE TOÀN DIỆN ==================== -->
<script>
function superPetCareApp() {
    return {
        
        // --- CUSTOMER & PET ADMIN HELPERS ---
        getPetOwnerName(pet) {
            if (!pet) return 'Trần Thị Mai';
            if (pet.ownerName) return pet.ownerName;
            if (pet.owner) return pet.owner;
            if (pet.ownerFullName) return pet.ownerFullName;
            if (pet.owner_id && this.adminCustomersList) {
                const found = this.adminCustomersList.find(c => c.id === pet.owner_id || c.customerId === pet.owner_id);
                if (found) return found.name;
            }
            return 'Trần Thị Mai';
        },

        getMembershipBadgeText(cust) {
            if (!cust) return 'Đồng';
            const m = ((cust.membership || cust.tier || cust.tierLabel || '') + '').toLowerCase();
            if (m.includes('plat') || m.includes('bạch kim')) return 'Bạch Kim';
            if (m.includes('gold') || m.includes('vàng')) return 'Vàng';
            if (m.includes('silv') || m.includes('bạc')) return 'Bạc';
            return 'Đồng';
        },

        getMembershipBadgeClass(cust) {
            const t = this.getMembershipBadgeText(cust);
            if (t === 'Bạch Kim') return 'bg-purple-100 text-purple-900 border border-purple-300 font-black';
            if (t === 'Vàng') return 'bg-amber-100 text-amber-900 border border-amber-300 font-extrabold';
            if (t === 'Bạc') return 'bg-slate-100 text-slate-800 border border-slate-300 font-bold';
            return 'bg-orange-100 text-orange-900 border border-orange-300 font-bold';
        },

        getMembershipIconClass(cust) {
            const t = this.getMembershipBadgeText(cust);
            if (t === 'Bạch Kim') return 'text-purple-600';
            if (t === 'Vàng') return 'text-amber-600';
            if (t === 'Bạc') return 'text-slate-500';
            return 'text-orange-600';
        },

        init() {
            // Normalize adminCustomersList customerId
            if (Array.isArray(this.adminCustomersList)) {
                this.adminCustomersList.forEach(c => {
                    if (!c.customerId) c.customerId = c.id;
                    if (!c.tier) c.tier = this.getMembershipBadgeText(c);
                });
            }

            // Normalize adminPetProfilesList petId and ownerName
            if (Array.isArray(this.adminPetProfilesList)) {
                this.adminPetProfilesList.forEach(p => {
                    if (!p.petId) p.petId = p.code;
                    if (!p.ownerName) p.ownerName = p.owner;
                });
            }

            // Normalize dogRooms and catRooms
            if (Array.isArray(this.dogRooms)) {
                this.dogRooms.forEach(r => {
                    if (!r.serviceId) r.serviceId = r.serviceCode;
                    if (!r.customerName) r.customerName = r.guestName;
                    if (r.status === 'empty') r.status = 'available';
                    if (r.status === 'deposit') r.status = 'reserved';
                });
            }
            if (Array.isArray(this.catRooms)) {
                this.catRooms.forEach(r => {
                    if (!r.serviceId) r.serviceId = r.serviceCode;
                    if (!r.customerName) r.customerName = r.guestName;
                    if (r.status === 'empty') r.status = 'available';
                    if (r.status === 'deposit') r.status = 'reserved';
                });
            }

            if (typeof window !== 'undefined') {
                const syncCustomerRoute = () => {
                    const rawHash = (window.location.hash || '').replace('#', '').trim().toLowerCase();
                    const urlParams = new URLSearchParams(window.location.search || '');
                    const tab = (urlParams.get('tab') || rawHash);
                    if (tab === 'booking' || tab === 'services' || tab === 'dichvu') {
                        this.activeCustomerTab = 'booking';
                    } else if (tab === 'shop' || tab === 'products' || tab === 'sanpham') {
                        this.activeCustomerTab = 'shop';
                    } else if (tab === 'petshare' || tab === 'community') {
                        this.activeCustomerTab = 'petshare';
                    } else if (tab === 'cart' || tab === 'giohang') {
                        this.activeCustomerTab = 'cart';
                        this.cartStep = 1;
                    } else if (tab === 'checkout' || tab === 'thanhtoan') {
                        this.activeCustomerTab = 'checkout';
                        this.cartStep = 2;
                    } else if (tab === 'account' || tab === 'profile' || tab === 'taikhoan') {
                        this.activeCustomerTab = 'account';
                    } else if (tab === 'orders' || tab === 'donhang') {
                        this.activeCustomerTab = 'orders';
                    } else if (tab === 'petcam') {
                        this.openPetCamModal();
                    } else if (tab === 'home' || tab === 'trangchu') {
                        this.activeCustomerTab = 'home';
                    }
                };
                syncCustomerRoute();
                window.addEventListener('hashchange', syncCustomerRoute);
                
                // Global Error Boundary listener to prevent unhandled JS errors from blanking UI
                window.addEventListener('error', (evt) => {
                    console.warn('[PetCare360 Safe ErrorBoundary Handled]:', evt.error || evt.message);
                });
            }
            this.syncPetBookingDetails(this.serviceBookingForm.petId);
            
            // Chuẩn hóa và đồng bộ thuộc tính image/img cho toàn bộ danh sách đơn hàng
            if (this.customerOrdersEnhanced && Array.isArray(this.customerOrdersEnhanced)) {
                this.customerOrdersEnhanced.forEach(ord => {
                    if (ord.items && Array.isArray(ord.items)) {
                        ord.items.forEach(it => {
                            const validImg = it.image || it.img || this.getItemImage(it);
                            it.image = validImg;
                            it.img = validImg;
                        });
                    }
                });
            }
            if (this.cart && Array.isArray(this.cart)) {
                this.cart.forEach(it => {
                    const validImg = it.image || it.img || this.getItemImage(it);
                    it.image = validImg;
                    it.img = validImg;
                });
            }
            if (this.hrAgent && typeof this.hrAgent.init === 'function') {
                this.hrAgent.init();
            }
        },

        // Trạng thái xác thực & Điều hướng
        isLoggedIn: false, // Mặc định khi vào là Khách chưa đăng nhập
        get isAuth() { return this.isLoggedIn; },
        set isAuth(val) { this.isLoggedIn = val; },
        get userToken() { return this.isLoggedIn ? 'mock-user-token-petcare-2026' : null; },
        currentRole: 'customer', // Mặc định hiển thị giao diện khách hàng
        activeCustomerTab: 'home', // 'home' | 'petshare' | 'shop' | 'booking' | 'orders' | 'profile' | 'faq' | 'legal'
        get currentTab() { return this.activeCustomerTab; },
        set currentTab(val) { this.activeCustomerTab = val; },

        activeAdminTab: 'dashboard', // 'dashboard' | 'appointments' | 'orders' | 'products' | 'pets' | 'analytics'
        get adminTab() { return this.activeAdminTab; },
        set adminTab(val) { this.activeAdminTab = val; },

        adminTimeFilter: 'all', // 'all' | 'today' | '7days' | 'month' | 'quarter'
        globalBranch: 'all', // 'all' | 'HN' | 'Q1' | 'Q7' | 'BT'
        currentOrderTypeTab: 'all',
        showLowStockOnly: false,
        sidebarOpen: false,

        // Thông báo hệ thống Admin
        showAdminNotifications: false,
        adminNotifications: [
            { id: 1, type: 'order', icon: 'fa-solid fa-receipt', title: 'Đơn hàng mới thanh toán', desc: 'Khách hàng Nguyễn Phương Thảo vừa thanh toán đơn ORD-8821 qua VietQR (700.000đ)', time: '2 phút trước', read: false },
            { id: 2, type: 'appointment', icon: 'fa-solid fa-calendar-check', title: 'Lịch hẹn mới được đặt', desc: 'Lịch Spa Cắt tỉa bé Bơ (Corgi) lúc 09:30 ngày 21/10 tại CN Quận 7 đã được ghi nhận', time: '15 phút trước', read: false },
            { id: 3, type: 'warning', icon: 'fa-solid fa-triangle-exclamation', title: 'Cảnh báo tồn kho an toàn', desc: 'Sản phẩm "Gel Dinh Dưỡng Virbac Nutri-plus" tại CN Quận 7 sắp hết hàng (còn 6 tuýp)', time: '35 phút trước', read: false },
            { id: 4, type: 'service', icon: 'fa-solid fa-stethoscope', title: 'Cập nhật trạng thái dịch vụ', desc: 'Lịch hẹn APT-1088 đã được Bác sĩ chuyển sang trạng thái: Đang tiếp khách', time: '1 giờ trước', read: false },
            { id: 5, type: 'system', icon: 'fa-solid fa-shield-cat', title: 'Hệ sinh thái PetCare360', desc: 'Hoàn tất chu kỳ tính điểm & cập nhật đặc quyền thành viên 6 tháng định kỳ Q4/2026', time: '2 giờ trước', read: false }
        ],

        // Bộ lọc & Tìm kiếm Khách hàng & Admin
        searchQuery: '',
        
        // ========================================================
        // ADMIN DASHBOARD & ADVANCED MANAGEMENT SYSTEM STATE
        // ========================================================
        adminDashboardTimeFilter: 'month', // 'today' | 'yesterday' | '7days' | 'month' | 'custom'
        dashboardChartMetric: 'revenue', // 'revenue' | 'profit' | 'orders'
        adminRevenueMetrics: {
            totalRevenue: 485620000,
            totalRevenueFormatted: '485.620.000đ',
            totalOrders: 1284,
            completedOrders: 1150,
            processingOrders: 134,
            averageOrderValue: 378000,
            aov: 378000,
            aovFormatted: '378.000đ',
            websiteTraffic: { pageviews: '48.290', visitors: '18.640', total: 48290 },
            growthRevenue: '+18.4%',
            growthOrders: '+12.6%',
            growthAov: '+5.2%',
            growthTraffic: '+24.8%',
            revenue: { current: 485620000, growth: '+18.4%', isUp: true },
            orders: { total: 1284, success: 1150, pending: 134, growth: '+12.6%', isUp: true },
            aovObj: { current: 378000, growth: '+5.2%', isUp: true },
            traffic: { pageviews: '48.290', visitors: '18.640', growth: '+24.8%', isUp: true }
        },
        get totalOrders() { return this.adminRevenueMetrics.totalOrders; },
        get averageOrderValue() { return this.adminRevenueMetrics.aov; },
        get websiteTraffic() { return this.adminRevenueMetrics.websiteTraffic; },
        get conversionFunnel() { return this.adminConversionFunnel; },
        adminTrafficSources: [
            { source: 'Google Search (Organic & Ads)', percent: 42, visits: '20.280', color: 'bg-blue-600', textCol: 'text-blue-600' },
            { source: 'Mạng xã hội (Facebook, TikTok, PetShare)', percent: 28, visits: '13.520', color: 'bg-pink-500', textCol: 'text-pink-600' },
            { source: 'Truy cập trực tiếp (Direct URL)', percent: 18, visits: '8.690', color: 'bg-emerald-500', textCol: 'text-emerald-600' },
            { source: 'Khách hàng cũ quay lại (Referral)', percent: 12, visits: '5.800', color: 'bg-amber-500', textCol: 'text-amber-600' }
        ],
        adminConversionFunnel: [
            { step: '1. Lượt truy cập Website', count: '48.290', percent: 100, rate: '100%', drop: null },
            { step: '2. Thêm vào giỏ hàng', count: '12.480', percent: 25.8, rate: '25.8%', drop: '-74.2%' },
            { step: '3. Tiến hành đặt hàng / hẹn', count: '3.820', percent: 7.9, rate: '7.9%', drop: '-69.4%' },
            { step: '4. Hoàn tất thanh toán', count: '1.284', percent: 3.36, rate: '3.36%', drop: '-66.4%' }
        ],
        adminTopProducts: [
            { rank: 1, sku: 'SKU-RC-01', name: 'Thức Ăn Hạt Royal Canin Mini Adult (Chó Nhỏ)', image: 'https://images.unsplash.com/photo-1589924691995-400dc9ecc119?auto=format&fit=crop&w=200&q=80', img: 'https://images.unsplash.com/photo-1589924691995-400dc9ecc119?auto=format&fit=crop&w=200&q=80', sold: 540, soldQty: 540, quantity_sold: 540, revenue: 280800000 },
            { rank: 2, sku: 'SKU-TC-02', name: 'Cát Đậu Nành Tofu Cature Kháng Khuẩn 6L', image: 'https://images.unsplash.com/photo-1518791841217-8f162f1e1131?auto=format&fit=crop&w=200&q=80', img: 'https://images.unsplash.com/photo-1518791841217-8f162f1e1131?auto=format&fit=crop&w=200&q=80', sold: 380, soldQty: 380, quantity_sold: 380, revenue: 55100000 },
            { rank: 3, sku: 'SKU-DV-03', name: 'Sữa Tắm Trị Nấm & Viêm Da Davis 4%', image: 'https://images.unsplash.com/photo-1584308666744-24d5c474f2ae?auto=format&fit=crop&w=200&q=80', img: 'https://images.unsplash.com/photo-1584308666744-24d5c474f2ae?auto=format&fit=crop&w=200&q=80', sold: 210, soldQty: 210, quantity_sold: 210, revenue: 49350000 },
            { rank: 4, sku: 'SKU-MG-04', name: 'Pate Monge Cá Hồi & Lê Tươi Siêu Mịn', image: 'https://images.unsplash.com/photo-1548767797-d8c844163c4c?auto=format&fit=crop&w=200&q=80', img: 'https://images.unsplash.com/photo-1548767797-d8c844163c4c?auto=format&fit=crop&w=200&q=80', sold: 490, soldQty: 490, quantity_sold: 490, revenue: 19600000 },
            { rank: 5, sku: 'SKU-BL-05', name: 'Xịt Khử Khuẩn Chuồng Trại Bioline', image: 'https://images.unsplash.com/photo-1583337130417-3346a1be7dee?auto=format&fit=crop&w=200&q=80', img: 'https://images.unsplash.com/photo-1583337130417-3346a1be7dee?auto=format&fit=crop&w=200&q=80', sold: 185, soldQty: 185, quantity_sold: 185, revenue: 24050000 }
        ],
        adminRecentOrders: [
            {
                orderId: '#PC-2026-1089',
                id: '#PC-2026-1089',
                customerName: 'Nguyễn Phương Thảo',
                customerEmail: 'thao.nguyen@gmail.com',
                customerPhone: '0988 123 456',
                phone: '0988 123 456',
                address: '123 Nguyễn Thị Minh Khai, Phường Bến Thành, Quận 1, TP. Hồ Chí Minh',
                total: 1720000,
                paymentMethod: 'vietqr',
                notes: 'Giao giờ hành chính, gọi trước 15 phút',
                status: 'DELIVERED',
                statusLabel: 'Hoàn thành'
            },
            {
                orderId: '#PC-2026-1088',
                id: '#PC-2026-1088',
                customerName: 'Lê Văn Cường',
                customerEmail: 'cuong.le@gmail.com',
                customerPhone: '0912 345 678',
                phone: '0912 345 678',
                address: '450 Nguyễn Thị Thập, P. Tân Quy, Quận 7, TP.HCM',
                total: 685000,
                paymentMethod: 'cod',
                notes: 'Kiểm tra hàng trước khi thanh toán',
                status: 'SHIPPED',
                statusLabel: 'Đang giao'
            },
            {
                orderId: '#PC-2026-1087',
                id: '#PC-2026-1087',
                customerName: 'Trần Thị Mai',
                customerEmail: 'mai.tran@gmail.com',
                customerPhone: '0901 234 567',
                phone: '0901 234 567',
                address: '88 Nguyễn Đình Chiểu, Phường Đa Kao, Quận 1, TP.HCM',
                total: 2450000,
                paymentMethod: 'momo',
                notes: 'Để trước cửa bảo vệ nếu vắng nhà',
                status: 'PENDING',
                statusLabel: 'Chờ xác nhận'
            },
            {
                orderId: '#PC-2026-1086',
                id: '#PC-2026-1086',
                customerName: 'Phạm Minh Đức',
                customerEmail: 'duc.pham@gmail.com',
                customerPhone: '0977 889 900',
                phone: '0977 889 900',
                address: '12 Bạch Đằng, Phường 24, Quận Bình Thạnh, TP.HCM',
                total: 350000,
                paymentMethod: 'vietqr',
                notes: 'Giao buổi sáng trước 11h',
                status: 'DELIVERED',
                statusLabel: 'Hoàn thành'
            },
            {
                orderId: '#PC-2026-1085',
                id: '#PC-2026-1085',
                customerName: 'Vũ Hoàng Long',
                customerEmail: 'long.vu@gmail.com',
                customerPhone: '0933 221 100',
                phone: '0933 221 100',
                address: '25 Lê Duẩn, Phường Bến Nghé, Quận 1, TP.HCM',
                total: 890000,
                paymentMethod: 'cod',
                notes: 'Khách đổi ý không nhận hàng',
                status: 'CANCELLED',
                statusLabel: 'Đã hủy'
            }
        ],

        // MODULE 3: QUẢN LÝ DỊCH VỤ LIST
        adminServicesList: [
            {
                serviceId: 'SRV2002',
                id: 'SRV2002',
                customerName: 'Lê Văn C',
                customerPhone: '0911 223 344',
                petName: 'Mèo Bông',
                petAvatar: 'https://images.unsplash.com/photo-1514888286974-6c03e2ca1dba?auto=format&fit=crop&w=200&q=80',
                petBreed: 'Mèo Anh Lông Dài',
                servicePackage: 'Spa',
                checkInTime: '14:00 - 16/10',
                checkOutTime: '16:30 - 16/10',
                total: 350000,
                paymentMethod: 'Chuyển khoản',
                petShipShipper: 'Nguyễn Văn Bình',
                depositStatus: 'Đã cọc',
                notes: 'Bé hơi nhát nước, nhờ kỹ thuật viên nhẹ tay tắm gội thảo mộc.',
                health: {
                    weight: '4.5 kg',
                    allergy: 'Dị ứng sữa bò và xà phòng mùi nồng',
                    diet: 'Hạt ngâm pate cá hồi'
                }
            },
            {
                serviceId: 'SRV2001',
                id: 'SRV2001',
                customerName: 'Trần Thị Mai',
                customerPhone: '0901 234 567',
                petName: 'Bé Bơ',
                petAvatar: 'https://images.unsplash.com/photo-1543466835-00a7907e9de1?auto=format&fit=crop&w=200&q=80',
                petBreed: 'Chó Corgi',
                servicePackage: 'Hotel',
                checkInTime: '08:30 - 28/10',
                checkOutTime: '17:00 - 30/10',
                total: 1250000,
                paymentMethod: 'VietQR',
                petShipShipper: 'Trần Thanh Phong',
                depositStatus: 'Đã cọc',
                notes: 'Gửi chuồng size M, khách tự mang hạt Royal Canin.',
                health: {
                    weight: '12 kg',
                    allergy: 'Dị ứng ngũ cốc, không ăn đồ ngọt',
                    diet: 'Hạt ngâm nước ấm 2 bữa/ngày'
                }
            },
            {
                serviceId: 'SRV2003',
                id: 'SRV2003',
                customerName: 'Nguyễn Phương Thảo',
                customerPhone: '0988 123 456',
                petName: 'Miu Miu',
                petAvatar: 'https://images.unsplash.com/photo-1533738363-b7f9aef128ce?auto=format&fit=crop&w=200&q=80',
                petBreed: 'Mèo Ba Tư',
                servicePackage: 'Grooming',
                checkInTime: '09:00 - 29/10',
                checkOutTime: '11:00 - 29/10',
                total: 450000,
                paymentMethod: 'MoMo',
                petShipShipper: 'Không có',
                depositStatus: 'Đã cọc',
                notes: 'Cắt tỉa tạo hình kiểu sư tử, sấy mát.',
                health: {
                    weight: '3.8 kg',
                    allergy: 'Không ghi nhận',
                    diet: 'Pate whiskas vị cá ngừ'
                }
            },
            {
                serviceId: 'SRV2004',
                id: 'SRV2004',
                customerName: 'Phạm Minh Đức',
                customerPhone: '0977 889 900',
                petName: 'Lucky',
                petAvatar: 'https://images.unsplash.com/photo-1583511655857-d19b40a7a54e?auto=format&fit=crop&w=200&q=80',
                petBreed: 'Chó Golden Retriever',
                servicePackage: 'Hotel',
                checkInTime: '10:00 - 01/11',
                checkOutTime: '18:00 - 05/11',
                total: 2100000,
                paymentMethod: 'Chuyển khoản',
                petShipShipper: 'Không có',
                depositStatus: 'Chưa cọc',
                notes: 'Đặt trước 4 đêm phòng VIP có máy lạnh và camera giám sát.',
                health: {
                    weight: '28 kg',
                    allergy: 'Dị ứng thịt gà công nghiệp',
                    diet: 'Thức ăn cao cấp của khách sạn'
                }
            }
        ],

        // MODULE 2: QUẢN LÝ ĐƠN HÀNG
        ordersSearchQuery: '',
        ordersStatusFilter: 'all',
        adminOrdersPage: 1,
        selectedAdminOrderDetail: null,
        adminOrderDetailModalOpen: false,

        // MODULE 3: QUẢN LÝ DỊCH VỤ
        servicesSearchQuery: '',
        servicesStatusFilter: 'all',
        servicesPackageFilter: 'all',
        adminServicesPage: 1,
        selectedAdminServiceDetail: null,
        adminServiceDetailModalOpen: false,

        // MODULE 4: QUẢN LÝ TỒN KHO & NHẬP KHO
        inventorySearchQuery: '',
        inventoryCategoryFilter: 'all',
        inventoryStockFilter: 'all',
        inventoryPage: 1,
        selectedInventorySKUs: [],
        adminRestockModalOpen: false,
        restockForm: {
            sku: 'FD-RC-001',
            productId: 'FD-RC-001',
            quantity: 20,
            branch: 'Cơ sở Chính: 88 Nguyễn Thị Minh Khai, Q1',
            qty: 20,
            unitPrice: 185000,
            supplier: 'Công ty Cổ phần Thú Cưng Việt Nam',
            notes: 'Phiếu nhập lô số L-2026-Q4, HSD 12/2027'
        },
        inventoryItems: [
            { id: 1, sku: 'SKU-RC-01', name: 'Thức Ăn Hạt Royal Canin Mini Adult (Chó Nhỏ)', img: 'https://images.unsplash.com/photo-1589924691995-400dc9ecc119?auto=format&fit=crop&w=150&q=80', image: 'https://images.unsplash.com/photo-1589924691995-400dc9ecc119?auto=format&fit=crop&w=150&q=80', category: 'Dùng để bán', catType: 'sale', buyPrice: 185000, sellPrice: 245000, stock: 48, stock_quantity: 48, unit: 'gói', status: 'in_stock', statusLabel: 'Còn hàng' },
            { id: 2, sku: 'SKU-TC-02', name: 'Cát Đậu Nành Tofu Cature Kháng Khuẩn 6L', img: 'https://images.unsplash.com/photo-1518791841217-8f162f1e1131?auto=format&fit=crop&w=150&q=80', image: 'https://images.unsplash.com/photo-1518791841217-8f162f1e1131?auto=format&fit=crop&w=150&q=80', category: 'Dùng để bán', catType: 'sale', buyPrice: 95000, sellPrice: 145000, stock: 85, stock_quantity: 85, unit: 'túi', status: 'in_stock', statusLabel: 'Còn hàng' },
            { id: 3, sku: 'SKU-DV-03', name: 'Sữa Tắm Trị Nấm & Viêm Da Davis 4% 355ml', img: 'https://images.unsplash.com/photo-1584308666744-24d5c474f2ae?auto=format&fit=crop&w=150&q=80', image: 'https://images.unsplash.com/photo-1584308666744-24d5c474f2ae?auto=format&fit=crop&w=150&q=80', category: 'Dùng cho cơ sở', catType: 'facility', buyPrice: 160000, sellPrice: 235000, stock: 6, stock_quantity: 6, unit: 'chai', status: 'low_stock', statusLabel: 'Sắp hết' },
            { id: 4, sku: 'SKU-MG-04', name: 'Pate Monge Cá Hồi & Lê Tươi Siêu Mịn', img: 'https://images.unsplash.com/photo-1548767797-d8c844163c4c?auto=format&fit=crop&w=150&q=80', image: 'https://images.unsplash.com/photo-1548767797-d8c844163c4c?auto=format&fit=crop&w=150&q=80', category: 'Dùng để bán', catType: 'sale', buyPrice: 28000, sellPrice: 42000, stock: 120, stock_quantity: 120, unit: 'hộp', status: 'in_stock', statusLabel: 'Còn hàng' },
            { id: 5, sku: 'SKU-BL-05', name: 'Xịt Khử Khuẩn Chuồng Trại Bioline 500ml', img: 'https://images.unsplash.com/photo-1583337130417-3346a1be7dee?auto=format&fit=crop&w=150&q=80', image: 'https://images.unsplash.com/photo-1583337130417-3346a1be7dee?auto=format&fit=crop&w=150&q=80', category: 'Dùng cho cơ sở', catType: 'facility', buyPrice: 85000, sellPrice: 130000, stock: 18, stock_quantity: 18, unit: 'chai', status: 'in_stock', statusLabel: 'Còn hàng' },
            { id: 6, sku: 'SKU-FL-06', name: 'Thuốc Nhỏ Gáy Trị Ve Rận Frontline Plus', img: 'https://images.unsplash.com/photo-1512069772995-ec65ed45afd6?auto=format&fit=crop&w=150&q=80', image: 'https://images.unsplash.com/photo-1512069772995-ec65ed45afd6?auto=format&fit=crop&w=150&q=80', category: 'Dùng để bán', catType: 'sale', buyPrice: 195000, sellPrice: 275000, stock: 0, stock_quantity: 0, unit: 'hộp', status: 'out_of_stock', statusLabel: 'Hết hàng' },
            { id: 7, sku: 'SKU-NP-07', name: 'Gel Dinh Dưỡng Virbac Nutri-plus 120g', img: 'https://images.unsplash.com/photo-1548199973-03cce0bbc87b?auto=format&fit=crop&w=150&q=80', image: 'https://images.unsplash.com/photo-1548199973-03cce0bbc87b?auto=format&fit=crop&w=150&q=80', category: 'Dùng cho cơ sở', catType: 'facility', buyPrice: 110000, sellPrice: 165000, stock: 5, stock_quantity: 5, unit: 'tuýp', status: 'low_stock', statusLabel: 'Sắp hết' },
            { id: 8, sku: 'SKU-CC-08', name: 'Bánh Thưởng Súp Ciao Churu Gà & Sò Điệp', img: 'https://images.unsplash.com/photo-1574158622682-e40e69881006?auto=format&fit=crop&w=150&q=80', image: 'https://images.unsplash.com/photo-1574158622682-e40e69881006?auto=format&fit=crop&w=150&q=80', category: 'Dùng để bán', catType: 'sale', buyPrice: 32000, sellPrice: 50000, stock: 65, stock_quantity: 65, unit: 'gói', status: 'in_stock', statusLabel: 'Còn hàng' },
            { id: 9, sku: 'SKU-SH-09', name: 'Khăn Tắm Siêu Thấm Hút Sợi Microfiber Spa', img: 'https://images.unsplash.com/photo-1583511655857-d19b40a7a54e?auto=format&fit=crop&w=150&q=80', image: 'https://images.unsplash.com/photo-1583511655857-d19b40a7a54e?auto=format&fit=crop&w=150&q=80', category: 'Dùng cho cơ sở', catType: 'facility', buyPrice: 45000, sellPrice: 70000, stock: 35, stock_quantity: 35, unit: 'chiếc', status: 'in_stock', statusLabel: 'Còn hàng' },
            { id: 10, sku: 'SKU-CL-10', name: 'Dung Dịch Vệ Sinh Tai & Kẽ Chân Bio-Groom 118ml', img: 'https://images.unsplash.com/photo-1584308666744-24d5c474f2ae?auto=format&fit=crop&w=150&q=80', image: 'https://images.unsplash.com/photo-1584308666744-24d5c474f2ae?auto=format&fit=crop&w=150&q=80', category: 'Dùng cho cơ sở', catType: 'facility', buyPrice: 90000, sellPrice: 135000, stock: 8, stock_quantity: 8, unit: 'chai', status: 'low_stock', statusLabel: 'Sắp hết' },
            { id: 11, sku: 'SKU-RC-11', name: 'Thức Ăn Hạt Royal Canin Kitten Cho Mèo Con 2kg', img: 'https://images.unsplash.com/photo-1514888286974-6c03e2ca1dba?auto=format&fit=crop&w=150&q=80', image: 'https://images.unsplash.com/photo-1514888286974-6c03e2ca1dba?auto=format&fit=crop&w=150&q=80', category: 'Dùng để bán', catType: 'sale', buyPrice: 280000, sellPrice: 380000, stock: 52, stock_quantity: 52, unit: 'gói', status: 'in_stock', statusLabel: 'Còn hàng' },
            { id: 12, sku: 'SKU-TG-12', name: 'Bột Cầm Máu Cắt Móng Chuyên Dụng Kwik Stop 14g', img: 'https://images.unsplash.com/photo-1583337130417-3346a1be7dee?auto=format&fit=crop&w=150&q=80', image: 'https://images.unsplash.com/photo-1583337130417-3346a1be7dee?auto=format&fit=crop&w=150&q=80', category: 'Dùng cho cơ sở', catType: 'facility', buyPrice: 120000, sellPrice: 180000, stock: 14, stock_quantity: 14, unit: 'hũ', status: 'in_stock', statusLabel: 'Còn hàng' },
            { id: 13, sku: 'SKU-DR-13', name: 'Dây Dắt Tự Động Kèm Đèn Led Ban Đêm Flexi', img: 'https://images.unsplash.com/photo-1548199973-03cce0bbc87b?auto=format&fit=crop&w=150&q=80', image: 'https://images.unsplash.com/photo-1548199973-03cce0bbc87b?auto=format&fit=crop&w=150&q=80', category: 'Dùng để bán', catType: 'sale', buyPrice: 210000, sellPrice: 320000, stock: 22, stock_quantity: 22, unit: 'bộ', status: 'in_stock', statusLabel: 'Còn hàng' },
            { id: 14, sku: 'SKU-SN-14', name: 'Xịt Dưỡng Lông Khử Tĩnh Điện Show Tech 500ml', img: 'https://images.unsplash.com/photo-1584308666744-24d5c474f2ae?auto=format&fit=crop&w=150&q=80', image: 'https://images.unsplash.com/photo-1584308666744-24d5c474f2ae?auto=format&fit=crop&w=150&q=80', category: 'Dùng cho cơ sở', catType: 'facility', buyPrice: 155000, sellPrice: 225000, stock: 12, stock_quantity: 12, unit: 'chai', status: 'in_stock', statusLabel: 'Còn hàng' }
        ],

        // MODULE 5: QUẢN LÝ HOTEL (20 PHÒNG CHÓ & 20 PHÒNG MÈO - GRID 5x4)
        activeHotelSubTab: 'dog',
        hotelActiveArea: 'dog', // 'dog' | 'cat'
        hotelStatusFilter: 'all', // 'all' | 'empty' | 'deposit' | 'occupied' | 'cleaning'
        selectedQueueServiceCode: null,
        dogRooms: [
            { id: 'CH-01', code: 'CH-01', status: 'occupied', serviceCode: 'SRV2002', petName: 'Bơ (Corgi 12kg)', guestName: 'Trần Thị Mai', checkInOut: '28/10 -> 30/10' },
            { id: 'CH-02', code: 'CH-02', status: 'deposit', serviceCode: 'SRV2004', petName: 'Lucky (Golden 24kg)', guestName: 'Lê Văn Cường', checkInOut: '29/10 -> 02/11' },
            { id: 'CH-03', code: 'CH-03', status: 'empty', serviceCode: null, petName: null, guestName: null, checkInOut: null },
            { id: 'CH-04', code: 'CH-04', status: 'cleaning', serviceCode: null, petName: null, guestName: null, checkInOut: null },
            { id: 'CH-05', code: 'CH-05', status: 'occupied', serviceCode: 'SRV2008', petName: 'Kiki (Husky 18kg)', guestName: 'Vũ Hoàng Long', checkInOut: '27/10 -> 29/10' },
            { id: 'CH-06', code: 'CH-06', status: 'empty', serviceCode: null, petName: null, guestName: null, checkInOut: null },
            { id: 'CH-07', code: 'CH-07', status: 'empty', serviceCode: null, petName: null, guestName: null, checkInOut: null },
            { id: 'CH-08', code: 'CH-08', status: 'deposit', serviceCode: 'SRV2011', petName: 'Bông (Poodle 3.5kg)', guestName: 'Nguyễn Phương Thảo', checkInOut: '30/10 -> 01/11' },
            { id: 'CH-09', code: 'CH-09', status: 'empty', serviceCode: null, petName: null, guestName: null, checkInOut: null },
            { id: 'CH-10', code: 'CH-10', status: 'occupied', serviceCode: 'SRV2015', petName: 'Milo (Chihuahua 2.8kg)', guestName: 'Phạm Minh Đức', checkInOut: '28/10 -> 31/10' },
            { id: 'CH-11', code: 'CH-11', status: 'empty', serviceCode: null, petName: null, guestName: null, checkInOut: null },
            { id: 'CH-12', code: 'CH-12', status: 'cleaning', serviceCode: null, petName: null, guestName: null, checkInOut: null },
            { id: 'CH-13', code: 'CH-13', status: 'empty', serviceCode: null, petName: null, guestName: null, checkInOut: null },
            { id: 'CH-14', code: 'CH-14', status: 'empty', serviceCode: null, petName: null, guestName: null, checkInOut: null },
            { id: 'CH-15', code: 'CH-15', status: 'deposit', serviceCode: 'SRV2022', petName: 'Susu (Shiba 9kg)', guestName: 'Đặng Thu Trang', checkInOut: '01/11 -> 04/11' },
            { id: 'CH-16', code: 'CH-16', status: 'empty', serviceCode: null, petName: null, guestName: null, checkInOut: null },
            { id: 'CH-17', code: 'CH-17', status: 'empty', serviceCode: null, petName: null, guestName: null, checkInOut: null },
            { id: 'CH-18', code: 'CH-18', status: 'occupied', serviceCode: 'SRV2030', petName: 'Ken (Samoyed 22kg)', guestName: 'Nguyễn Hoàng Giang', checkInOut: '27/10 -> 03/11' },
            { id: 'CH-19', code: 'CH-19', status: 'empty', serviceCode: null, petName: null, guestName: null, checkInOut: null },
            { id: 'CH-20', code: 'CH-20', status: 'empty', serviceCode: null, petName: null, guestName: null, checkInOut: null }
        ],
        catRooms: [
            { id: 'ME-01', code: 'ME-01', status: 'occupied', serviceCode: 'SRV2005', petName: 'Miu (Anh lông ngắn 4kg)', guestName: 'Phạm Minh Thảo', checkInOut: '28/10 -> 31/10' },
            { id: 'ME-02', code: 'ME-02', status: 'deposit', serviceCode: 'SRV2009', petName: 'Bánh Mì (Mèo Ta 3kg)', guestName: 'Lê Văn Cường', checkInOut: '29/10 -> 01/11' },
            { id: 'ME-03', code: 'ME-03', status: 'empty', serviceCode: null, petName: null, guestName: null, checkInOut: null },
            { id: 'ME-04', code: 'ME-04', status: 'empty', serviceCode: null, petName: null, guestName: null, checkInOut: null },
            { id: 'ME-05', code: 'ME-05', status: 'occupied', serviceCode: 'SRV2018', petName: 'Sữa (Ba Tư 4.5kg)', guestName: 'Trần Thị Mai', checkInOut: '28/10 -> 30/10' },
            { id: 'ME-06', code: 'ME-06', status: 'cleaning', serviceCode: null, petName: null, guestName: null, checkInOut: null },
            { id: 'ME-07', code: 'ME-07', status: 'empty', serviceCode: null, petName: null, guestName: null, checkInOut: null },
            { id: 'ME-08', code: 'ME-08', status: 'empty', serviceCode: null, petName: null, guestName: null, checkInOut: null },
            { id: 'ME-09', code: 'ME-09', status: 'deposit', serviceCode: 'SRV2026', petName: 'Mun (Xiêm 3.2kg)', guestName: 'Nguyễn Văn Bình', checkInOut: '31/10 -> 03/11' },
            { id: 'ME-10', code: 'ME-10', status: 'empty', serviceCode: null, petName: null, guestName: null, checkInOut: null },
            { id: 'ME-11', code: 'ME-11', status: 'empty', serviceCode: null, petName: null, guestName: null, checkInOut: null },
            { id: 'ME-12', code: 'ME-12', status: 'occupied', serviceCode: 'SRV2035', petName: 'Cà Phê (Bengal 5kg)', guestName: 'Vũ Hoàng Long', checkInOut: '27/10 -> 29/10' },
            { id: 'ME-13', code: 'ME-13', status: 'empty', serviceCode: null, petName: null, guestName: null, checkInOut: null },
            { id: 'ME-14', code: 'ME-14', status: 'cleaning', serviceCode: null, petName: null, guestName: null, checkInOut: null },
            { id: 'ME-15', code: 'ME-15', status: 'empty', serviceCode: null, petName: null, guestName: null, checkInOut: null },
            { id: 'ME-16', code: 'ME-16', status: 'empty', serviceCode: null, petName: null, guestName: null, checkInOut: null },
            { id: 'ME-17', code: 'ME-17', status: 'deposit', serviceCode: 'SRV2042', petName: 'Mây (Scottish Fold 3.8kg)', guestName: 'Nguyễn Phương Thảo', checkInOut: '01/11 -> 05/11' },
            { id: 'ME-18', code: 'ME-18', status: 'empty', serviceCode: null, petName: null, guestName: null, checkInOut: null },
            { id: 'ME-19', code: 'ME-19', status: 'empty', serviceCode: null, petName: null, guestName: null, checkInOut: null },
            { id: 'ME-20', code: 'ME-20', status: 'empty', serviceCode: null, petName: null, guestName: null, checkInOut: null }
        ],
        hotelDepositQueue: [
            { serviceId: 'SRV2002', serviceCode: 'SRV2002', petName: 'Bé Bơ', breed: 'Chó Corgi (12kg)', customerName: 'Trần Thị Mai', owner: 'Trần Thị Mai', phone: '0901 234 567', checkIn: '28/10 -> 30/10', dateRange: '28/10 -> 30/10' },
            { serviceId: 'SRV2005', serviceCode: 'SRV2005', petName: 'Bé Miu', breed: 'Mèo Anh lông ngắn (4.2kg)', customerName: 'Phạm Minh Thảo', owner: 'Phạm Minh Thảo', phone: '0988 776 655', checkIn: '29/10 -> 01/11', dateRange: '29/10 -> 01/11' },
            { serviceId: 'SRV2008', serviceCode: 'SRV2008', petName: 'Bé Đậu', breed: 'Chó Poodle (3.8kg)', customerName: 'Lê Hoàng Nam', owner: 'Lê Hoàng Nam', phone: '0912 334 455', checkIn: '30/10 -> 02/11', dateRange: '30/10 -> 02/11' },
            { serviceId: 'SRV2012', serviceCode: 'SRV2012', petName: 'Bé Sim', breed: 'Mèo Ba Tư (3.5kg)', customerName: 'Vũ Hoàng Long', owner: 'Vũ Hoàng Long', phone: '0933 221 100', checkIn: '31/10 -> 03/11', dateRange: '31/10 -> 03/11' }
        ],

        // MODULE 6: QUẢN LÝ NHÂN SỰ (INLINE EDITABLE CA LÀM & LỊCH CA TUẦN)
        staffSearchQuery: '',
        selectedStaffProfile: null,
        adminStaffProfileModalOpen: false,
        staffList: [
            {
                id: 'PetStaff0001',
                staffId: 'PetStaff0001',
                weeklySchedule: ['T2', 'T3', 'T4', 'T5', 'T6'],
                name: 'Nguyễn Văn Bình',
                role: 'Chuyên gia chăm sóc',
                roleColor: 'bg-emerald-100 text-emerald-800 border-emerald-200',
                shift: '8h-12h',
                schedule: { T2: true, T3: true, T4: true, T5: true, T6: true, T7: false, CN: false },
                avatar: 'https://images.unsplash.com/photo-1622253692010-333f2da6031d?auto=format&fit=crop&w=150&q=80',
                phone: '0918 223 344',
                email: 'binh.nguyen@petcare360.vn',
                degree: 'Chuyên Gia Chăm Sóc - ĐH Nông Lâm TP.HCM (Tốt nghiệp Giỏi)',
                specialties: 'Ngoại khoa, Phẫu thuật chỉnh hình, Cấp cứu 24/7',
                bio: 'Hơn 7 năm kinh nghiệm công tác tại các trung tâm chăm sóc thú cưng quốc tế. Trực ban và chăm sóc đặc biệt.'
            },
            {
                id: 'PetStaff0002',
                staffId: 'PetStaff0002',
                weeklySchedule: ['T2', 'T3', 'T4', 'T5', 'T7'],
                name: 'Trần Thị Thanh',
                role: 'Nhân viên chăm sóc',
                roleColor: 'bg-indigo-100 text-indigo-800 border-indigo-200',
                shift: '12h-17h',
                schedule: { T2: true, T3: true, T4: true, T5: true, T6: false, T7: true, CN: false },
                avatar: 'https://images.unsplash.com/photo-1544005313-94ddf0286df2?auto=format&fit=crop&w=150&q=80',
                phone: '0903 889 911',
                email: 'thanh.tran@petcare360.vn',
                degree: 'Chứng chỉ Pet Grooming Master Level B - Hàn Quốc',
                specialties: 'Spa sục khí bọt Nano, Cắt tỉa Show, Nhuộm lông nghệ thuật',
                bio: '5 năm kinh nghiệm Stylist thú cưng chuyên nghiệp, mát tay với các bé nhút nhát.'
            },
            {
                id: 'PetStaff0003',
                staffId: 'PetStaff0003',
                weeklySchedule: ['T2', 'T3', 'T4', 'CN'],
                name: 'Lê Hoàng Nam',
                role: 'PetShip',
                roleColor: 'bg-orange-100 text-orange-800 border-orange-200',
                shift: '8h-12h',
                schedule: { T2: true, T3: true, T4: true, T5: false, T6: true, T7: false, CN: true },
                avatar: 'https://images.unsplash.com/photo-1507003211169-0a1dd7228f2d?auto=format&fit=crop&w=150&q=80',
                phone: '0912 345 678',
                email: 'nam.le@petcare360.vn',
                degree: 'Bằng lái B2 • Chứng chỉ cứu hộ thú cưng căn bản',
                specialties: 'Điều phối xe chuyên dụng, Kỹ thuật bế và cố định pet an toàn',
                bio: 'Hơn 3.000 chuyến đưa đón thú cưng an toàn tuyệt đối khu vực TP.HCM.'
            },
            {
                id: 'PetStaff0004',
                staffId: 'PetStaff0004',
                weeklySchedule: ['T3', 'T4', 'T5', 'T6', 'T7'],
                name: 'Phạm Minh Đức',
                role: 'Nhân viên bán hàng',
                roleColor: 'bg-teal-100 text-teal-800 border-teal-200',
                shift: '17h-21h',
                schedule: { T2: false, T3: true, T4: true, T5: true, T6: true, T7: true, CN: false },
                avatar: 'https://images.unsplash.com/photo-1500648767791-00dcc994a43e?auto=format&fit=crop&w=150&q=80',
                phone: '0977 889 900',
                email: 'duc.pham@petcare360.vn',
                degree: 'Cử nhân Quản trị Kinh doanh - ĐH Kinh Tế',
                specialties: 'Tư vấn dinh dưỡng chuyên sâu, Chăm sóc khách hàng VIP',
                bio: 'Am hiểu tường tận các dòng hạt y khoa, thuốc đặc trị và chế độ dinh dưỡng thú cưng.'
            },
            {
                id: 'PetStaff0005',
                staffId: 'PetStaff0005',
                weeklySchedule: ['T2', 'T4', 'T5', 'T6', 'CN'],
                name: 'Đặng Thu Trang',
                role: 'Dọn dẹp',
                roleColor: 'bg-slate-100 text-slate-800 border-slate-200',
                shift: '12h-17h',
                schedule: { T2: true, T3: false, T4: true, T5: true, T6: true, T7: false, CN: true },
                avatar: 'https://images.unsplash.com/photo-1534528741775-53994a69daeb?auto=format&fit=crop&w=150&q=80',
                phone: '0988 554 433',
                email: 'trang.dang@petcare360.vn',
                degree: 'Chứng chỉ Khử trùng & An toàn sinh học Cơ sở Chăm sóc Thú cưng',
                specialties: 'Vệ sinh khử khuẩn buồng Pet Hotel, Khử mùi sinh học',
                bio: 'Đảm bảo môi trường lưu trú của các bé luôn thơm mát và sạch khuẩn chuẩn 5 sao.'
            }
        ],

        // MODULE 7: QUẢN LÝ KHÁCH HÀNG
        adminCustomerSearch: '',
        customerTierFilter: 'all',
        selectedCustomerTransactions: null,
        customerTransactionModalOpen: false,
        selectedCustomerChat: null,
        customerChatDrawerOpen: false,
        adminCustomerChatInput: '',
        adminCustomersList: [
            {
                id: 'CUST0001',
                name: 'Trần Thị Mai',
                avatar: 'https://images.unsplash.com/photo-1544005313-94ddf0286df2?auto=format&fit=crop&w=150&q=80',
                contact: '0901 234 567 • mai.tran@gmail.com',
                phone: '0901 234 567',
                email: 'mai.tran@gmail.com',
                membership: 'gold',
                tierLabel: 'Vàng (Gold)',
                badgeClass: 'bg-amber-100 text-amber-800 border-amber-300 font-extrabold',
                petsCount: 2,
                petsDesc: '2 (Chó Corgi Bơ, Mèo Ba Tư)',
                totalSpent: 15500000,
                history: [
                    { date: '28/10/2026', code: 'SRV2002', type: 'Dịch vụ Spa & Hotel', total: 1720000, status: 'Đã cọc' },
                    { date: '15/10/2026', code: '#PC-2026-0980', type: 'Đơn hàng Sản phẩm', total: 685000, status: 'Hoàn thành' },
                    { date: '25/09/2026', code: 'SRV1890', type: 'Tiêm phòng dại & Khám', total: 450000, status: 'Hoàn thành' },
                    { date: '10/09/2026', code: '#PC-2026-0850', type: 'Đơn hàng Sản phẩm', total: 1250000, status: 'Hoàn thành' }
                ]
            },
            {
                id: 'CUST0002',
                name: 'Lê Văn Cường',
                avatar: 'https://images.unsplash.com/photo-1507003211169-0a1dd7228f2d?auto=format&fit=crop&w=150&q=80',
                contact: '0912 345 678 • cuong.le@gmail.com',
                phone: '0912 345 678',
                email: 'cuong.le@gmail.com',
                membership: 'platinum',
                tierLabel: 'Bạch Kim (Platinum)',
                badgeClass: 'bg-slate-900 text-cyan-300 border-slate-700 font-black',
                petsCount: 3,
                petsDesc: '3 (Golden Lucky, Poodle, Mèo Anh)',
                totalSpent: 34200000,
                history: [
                    { date: '27/10/2026', code: '#PC-2026-1088', type: 'Đơn hàng Sản phẩm', total: 685000, status: 'Đang giao' },
                    { date: '20/10/2026', code: 'SRV1995', type: 'Pet Hotel 5 Sao (7 ngày)', total: 3500000, status: 'Hoàn thành' },
                    { date: '05/10/2026', code: '#PC-2026-0910', type: 'Đơn hàng Sản phẩm', total: 2150000, status: 'Hoàn thành' }
                ]
            },
            {
                id: 'CUST0003',
                name: 'Nguyễn Hoàng Giang',
                avatar: 'https://images.unsplash.com/photo-1500648767791-00dcc994a43e?auto=format&fit=crop&w=150&q=80',
                contact: '0909 123 456 • giang.nguyen@tdtu.edu.vn',
                phone: '0909 123 456',
                email: 'giang.nguyen@tdtu.edu.vn',
                membership: 'gold',
                tierLabel: 'Vàng (Gold)',
                badgeClass: 'bg-amber-100 text-amber-800 border-amber-300 font-extrabold',
                petsCount: 1,
                petsDesc: '1 (Chó Corgi Bơ 12kg)',
                totalSpent: 18900000,
                history: [
                    { date: '28/10/2026', code: 'SRV2018', type: 'Spa Tắm Sấy & Cắt Tỉa', total: 800000, status: 'Đang tiếp khách' },
                    { date: '18/10/2026', code: '#PC-2026-1020', type: 'Đơn hàng Hạt Orijen', total: 1450000, status: 'Hoàn thành' }
                ]
            },
            {
                id: 'CUST0004',
                name: 'Phạm Minh Thảo',
                avatar: 'https://images.unsplash.com/photo-1534528741775-53994a69daeb?auto=format&fit=crop&w=150&q=80',
                contact: '0988 776 655 • thao.pham@gmail.com',
                phone: '0988 776 655',
                email: 'thao.pham@gmail.com',
                membership: 'silver',
                tierLabel: 'Bạc (Silver)',
                badgeClass: 'bg-slate-200 text-slate-700 border-slate-300 font-bold',
                petsCount: 1,
                petsDesc: '1 (Mèo Miu 4.2kg)',
                totalSpent: 6800000,
                history: [
                    { date: '28/10/2026', code: 'SRV2005', type: 'Pet Hotel Mèo (3 ngày)', total: 750000, status: 'Đã cọc' },
                    { date: '12/10/2026', code: '#PC-2026-0955', type: 'Cát Đậu Nành Tofu', total: 290000, status: 'Hoàn thành' }
                ]
            },
            {
                id: 'CUST0005',
                name: 'Vũ Hoàng Long',
                avatar: 'https://images.unsplash.com/photo-1492562080023-ab3db95bfbce?auto=format&fit=crop&w=150&q=80',
                contact: '0933 221 100 • long.vu@gmail.com',
                phone: '0933 221 100',
                email: 'long.vu@gmail.com',
                membership: 'bronze',
                tierLabel: 'Đồng (Bronze)',
                badgeClass: 'bg-amber-800/10 text-amber-900 border-amber-800/20 font-bold',
                petsCount: 1,
                petsDesc: '1 (Chó Husky Kiki)',
                totalSpent: 2450000,
                history: [
                    { date: '27/10/2026', code: '#PC-2026-1085', type: 'Đơn hàng Bát ăn & Balo', total: 890000, status: 'Đã hủy' },
                    { date: '01/10/2026', code: 'SRV1810', type: 'Khám tổng quát & Tẩy giun', total: 350000, status: 'Hoàn thành' }
                ]
            }
        ],

        // MODULE 8: HỒ SƠ THÚ CƯNG
        petProfilesSearch: '',
        petProfilesStatusFilter: 'all',
        selectedPetHealthBook: null,
        adminPetHealthBookModalOpen: false,
        adminPetProfilesList: [
            {
                code: 'PET0001',
                name: 'Bơ (Butter)',
                species: 'Chó',
                breed: 'Corgi Pembroke',
                owner: 'Trần Thị Mai',
                ownerPhone: '0901 234 567',
                weight: '12 kg',
                age: '2.5 tuổi',
                gender: 'Đực',
                neutered: 'Đã triệt sản',
                status: 'Khỏe mạnh',
                statusClass: 'bg-emerald-100 text-emerald-800 border-emerald-200',
                avatar: 'https://images.unsplash.com/photo-1612536057832-2ff7ead58194?auto=format&fit=crop&w=300&q=80',
                vaccines: [
                    { name: 'Vắc xin 7 bệnh DHPPi + L', date: '15/06/2026', done: true },
                    { name: 'Vắc xin phòng Dại (Rabies)', date: '15/06/2026', done: true },
                    { name: 'Tẩy giun & Nhỏ gáy định kỳ', date: '01/10/2026', done: true }
                ],
                allergies: 'Dị ứng đạm thịt gà công nghiệp (Gây đỏ tai & ngứa kẽ chân)',
                medications: 'Không có đơn thuốc hiện tại. Bổ sung dầu cá Omega-3 hàng ngày',
                diet: 'Khách tự mang hạt Royal Canin Corgi + Pate cá hồi tươi (2 bữa/ngày)',
                habits: 'Đi vệ sinh ngoài sân cỏ tự nhiên, đi dạo 2 lần sáng và chiều',
                personality: 'Thân thiện, hoạt bát, rất thích được gãi bụng. Hơi sợ tiếng sấm sét'
            },
            {
                code: 'PET0002',
                name: 'Lucky',
                species: 'Chó',
                breed: 'Golden Retriever',
                owner: 'Lê Văn Cường',
                ownerPhone: '0912 345 678',
                weight: '24 kg',
                age: '3 tuổi',
                gender: 'Đực',
                neutered: 'Đã triệt sản',
                status: 'Lưu chuồng',
                statusClass: 'bg-blue-100 text-blue-800 border-blue-200',
                avatar: 'https://images.unsplash.com/photo-1552053831-71594a27632d?auto=format&fit=crop&w=300&q=80',
                vaccines: [
                    { name: 'Vắc xin 7 bệnh', date: '05/04/2026', done: true },
                    { name: 'Vắc xin Dại', date: '05/04/2026', done: true }
                ],
                allergies: 'Không có dị ứng',
                medications: 'Glucosamine hỗ trợ khớp háng 1 viên/sáng',
                diet: 'Dùng thực đơn thịt bò & rau củ của Pet Hotel',
                habits: 'Đi vệ sinh khay lót lớn hoặc sân cỏ',
                personality: 'Ngoan ngoãn, thích bơi lội, hòa đồng với mọi bé cưng'
            },
            {
                code: 'PET0003',
                name: 'Miu',
                species: 'Mèo',
                breed: 'Anh lông ngắn (BSH)',
                owner: 'Phạm Minh Thảo',
                ownerPhone: '0988 776 655',
                weight: '4.2 kg',
                age: '1.5 tuổi',
                gender: 'Cái',
                neutered: 'Đã triệt sản',
                status: 'Khỏe mạnh',
                statusClass: 'bg-emerald-100 text-emerald-800 border-emerald-200',
                avatar: 'https://images.unsplash.com/photo-1514888286974-6c03e2ca1dba?auto=format&fit=crop&w=300&q=80',
                vaccines: [
                    { name: 'Vắc xin 4 bệnh Mèo PureVax', date: '10/05/2026', done: true },
                    { name: 'Phòng Dại', date: '10/05/2026', done: true }
                ],
                allergies: 'Dị ứng thức ăn có ngũ cốc (Gluten)',
                medications: 'Không',
                diet: 'Pate Monge Cá hồi + Hạt không ngũ cốc Orijen Cat',
                habits: 'Dùng cát đậu nành Tofu tự nhiên trong khay kín',
                personality: 'Điềm tĩnh, thích nằm đệm sưởi ấm, không thích bị bế lâu'
            },
            {
                code: 'PET0004',
                name: 'Kiki',
                species: 'Chó',
                breed: 'Husky Siberian',
                owner: 'Vũ Hoàng Long',
                ownerPhone: '0933 221 100',
                weight: '18 kg',
                age: '2 tuổi',
                gender: 'Đực',
                neutered: 'Chưa triệt sản',
                status: 'Đang ốm',
                statusClass: 'bg-rose-100 text-rose-800 border-rose-200',
                avatar: 'https://images.unsplash.com/photo-1605568427561-40dd23c2acea?auto=format&fit=crop&w=300&q=80',
                vaccines: [
                    { name: 'Vắc xin 7 bệnh', date: '12/01/2026', done: true }
                ],
                allergies: 'Nhạy cảm thời tiết nóng ẩm (Dễ viêm da kẽ ngón)',
                medications: 'Thuốc kháng viêm da & bôi xịt Derma Spray lúc 10:00 & 19:00',
                diet: 'Hạt dinh dưỡng hạt mềm + Ức gà luộc',
                habits: 'Đi vệ sinh ngoài trời có người dắt',
                personality: 'Tăng động, thích hú nói chuyện, cần phòng máy lạnh mát mẻ 22 độ'
            }
        ],

        // MODULE 9: FLOW PETSHIP
        petShipFlowTab: 'services', // 'services' | 'orders'
        selectedPetShipControl: null,
        adminPetShipControlModalOpen: false,
        adminPetShipSosModalOpen: false,
        petShipSosForm: {
            reason: 'Khách vắng mặt tại điểm đón',
            surcharge: 50000,
            notes: 'Gọi 3 cuộc chuông nhưng khách không bắt máy. Đã chờ 15 phút tại cổng.'
        },
        availableShippers: ['Nguyễn Văn Bình', 'Trần Thanh Phong', 'Lê Hoàng Nam', 'Phạm Minh Đức'],
        petShipPhysicalList: [
            { id: 'ORD1001', code: '#PC-2026-1088', productSummary: '2x Thức Ăn Hạt Royal Canin Mini Adult (3kg)', customerName: 'Lê Văn Cường', phone: '0912 345 678', address: '450 Nguyễn Thị Thập, P. Tân Quy, Quận 7, TP.HCM', total: 1040000, paymentMethod: 'Chuyển khoản VietQR', notes: 'Giao giờ hành chính, gọi trước 15 phút', status: 'delivering', shipper: 'Trần Thanh Phong' },
            { id: 'ORD1002', code: '#PC-2026-1087', productSummary: '1x Cát Tofu 6L + 1x Sữa Tắm Davis 355ml', customerName: 'Trần Thị Mai', phone: '0901 234 567', address: '88 Nguyễn Thị Minh Khai, P. Đa Kao, Quận 1, TP.HCM', total: 380000, paymentMethod: 'COD', notes: 'Để trước cửa bảo vệ nếu vắng nhà', status: 'pending', shipper: 'Chưa gán' }
        ],
        activePetShipSubTab: 'service',
        availableShippers: ['Lê Hoàng Nam', 'Trần Văn Mạnh', 'Nguyễn Quốc Tuấn', 'Tài xế đối tác Ahamove'],
        petShipServiceList: [
            {
                id: 'SRV2002',
                customerName: 'Lê Văn C',
                phone: '0911 223 344',
                address: '128 Huỳnh Tấn Phát, Phường Tân Phú, Quận 7, TP.HCM',
                petName: 'Mèo Bông',
                petBreed: 'Mèo Anh Lông Dài (4.5kg)',
                servicePackage: 'Spa & Grooming Cắt Tỉa Toàn Diện',
                packageType: 'Spa',
                bookingTime: '14:00 - 16/10/2026',
                totalAmount: 350000,
                total: 350000,
                package: 'Spa',
                time: '14:00 - 16/10',
                payment: 'Chuyển khoản',
                paymentMethod: 'Chuyển khoản VietQR',
                status: 'deposited',
                statusLabel: 'Đã cọc',
                shipper: 'Nguyễn Văn Bình',
                otpPickup: '8921',
                otpReturn: '4452',
                checkpoints: {
                    phase1Done: true,
                    pickupPhoto: 'https://images.unsplash.com/photo-1514888286974-6c03e2ca1dba?auto=format&fit=crop&w=400&q=80',
                    phase2Done: true,
                    storeQrScanned: true,
                    phase3Done: false,
                    returnPhoto: null
                }
            },
            {
                id: 'SRV2005',
                customerName: 'Trần Thị Mai',
                phone: '0901 234 567',
                address: '125 Hoàng Quốc Việt, Phường Đa Kao, Quận 1, TP.HCM',
                petName: 'Bé Bơ',
                petBreed: 'Chó Corgi (12kg)',
                servicePackage: 'Pet Hotel 5 Sao (Phòng VIP Chó)',
                packageType: 'Hotel',
                bookingTime: '09:00 - 28/10/2026',
                totalAmount: 920000,
                paymentMethod: 'Ví điện tử MoMo',
                status: 'deposited',
                statusLabel: 'Đã cọc',
                shipper: 'Lê Hoàng Nam',
                otpPickup: '1209',
                otpReturn: '7823',
                checkpoints: {
                    phase1Done: true,
                    pickupPhoto: 'https://images.unsplash.com/photo-1612536057832-2ff7ead58194?auto=format&fit=crop&w=400&q=80',
                    phase2Done: false,
                    storeQrScanned: false,
                    phase3Done: false,
                    returnPhoto: null
                }
            }
        ],

        // ==================== 1. SẢN PHẨM & E-COMMERCE CATALOG & DETAIL ====================
        shopViewMode: 'catalog', // 'catalog' | 'detail'
        shopSpecies: '', // '' | 'Chó' | 'Mèo' | 'Thỏ'
        shopProductType: '', // '' | 'Thức ăn hạt' | 'Pate' | 'Cát vệ sinh' | 'Phụ kiện & Đồ chơi' | 'Thuốc thú y'
        shopBrand: '',
        shopMaxPrice: 1500000,
        shopExpressShip: false,
        shopSortBy: 'newest', // 'newest' | 'bestseller' | 'price_asc' | 'price_desc'
        shopCurrentPage: 1,
        shopPageSize: 12,
                shopCategory: '', // '' = Tất cả | 'Thức ăn & Dinh dưỡng' | 'Phụ kiện & Vệ sinh' | 'Thuốc & Y tế'

        // BẢNG GIÁ KHÁCH SẠN THÚ CƯNG 5 SAO DUY NHẤT ÁP DỤNG CHUNG CHO CHÓ & MÈO THEO CÂN NẶNG
        baseServicePrice: 350000,
        selectedWeightSize: '8kg - 12kg',
        hotelPopupRow: null,
        currentPetGroomingTier: '8kg-12kg',
        currentPetHotelTier: '8kg - 12kg',
        groomingIncludeSpa: true,
        groomingCutType: 'grooming', // 'grooming' | 'shave' | 'none'
        selectedBaseService: {
            id: 'hotel_overnight_8-12',
            name: 'Khách Sạn Thú Cưng Tiêu Chuẩn 5 Sao (Lưu Trú Qua Đêm 24h - 8kg - 12kg)',
            category: 'hotel',
            type: 'overnight',
            weightTier: '8kg - 12kg',
            price: 350000,
            duration: 'Lưu trú theo ngày (24h)'
        },
        // BẢNG GIÁ KHÁCH SẠN THÚ CƯNG THEO PHÂN HẠNG CÂN NẶNG (7 SIZE CHUẨN DÙNG CHUNG CHÓ & MÈO)
        petHotelWeightPriceList: [
            { size: 'Dưới 2kg', duration: 'Lưu trú theo ngày (24h)', price: 200000, daycarePrice: 140000, desc: 'Mèo sơ sinh, cún siêu nhỏ (Chihuahua teacup, Tiny Poodle, Phốc sơ sinh)' },
            { size: '2kg - 5kg', duration: 'Lưu trú theo ngày (24h)', price: 250000, daycarePrice: 180000, desc: 'Mèo trưởng thành, chó nhỏ (Poodle Toy, Phốc sóc, Phốc hươu)' },
            { size: '5kg - 8kg', duration: 'Lưu trú theo ngày (24h)', price: 300000, daycarePrice: 220000, desc: 'Mèo lớn (Mèo Anh lông ngắn/dài, Ba Tư), chó nhỏ (Bắc Kinh, Pug)' },
            { size: '8kg - 12kg', duration: 'Lưu trú theo ngày (24h)', price: 350000, daycarePrice: 260000, desc: 'Corgi, Shiba Inu, French Bulldog, Mèo khổng lồ Maine Coon' },
            { size: '12kg - 18kg', duration: 'Lưu trú theo ngày (24h)', price: 400000, daycarePrice: 300000, desc: 'Border Collie, Bull Anh, Beagle, Cocker Spaniel, chó tầm trung' },
            { size: '18kg - 25kg', duration: 'Lưu trú theo ngày (24h)', price: 450000, daycarePrice: 340000, desc: 'Husky, Samoyed, Golden Retriever nhỏ, Chó Phú Quốc, chó cỡ lớn' },
            { size: 'Trên 25kg', duration: 'Lưu trú theo ngày (24h)', price: 500000, daycarePrice: 380000, desc: 'Alaska Malamute, Golden lớn, Labrador, Doberman, Becgie' }
        ],

        hotelExtraServicesList: [
            { name: 'Tắm sấy khử khuẩn trước khi check-out', price: '50.000 đ' },
            { name: 'Xe đưa đón PetShip360 tận nhà', price: '60.000 đ / lượt' },
            { name: 'Cắt mài móng & Vệ sinh tai mắt', price: '40.000 đ' },
            { name: 'Khẩu phần thịt bò/cá hồi áp chảo tươi', price: '50.000 đ / bữa' }
        ],

        // Fallback mock array gồm 8 object sản phẩm thú cưng chuẩn thiết kế
        fallbackRelatedProducts: [
            { id: 1, name: 'Thức Ăn Hạt Royal Canin Mini Adult (Chó Nhỏ)', brand: 'Royal Canin (Pháp)', category: 'Thức ăn & Dinh dưỡng', price: 360000, originalPrice: 420000, discountPercent: '-15%', rating: 4.9, sold: 1420, image: 'https://images.unsplash.com/photo-1589924691995-400dc9ecc119?auto=format&fit=crop&w=500&q=80', expressShip: true },
            { id: 2, name: 'Hạt Royal Canin Kitten Dinh Dưỡng Toàn Diện Cho Mèo Con', brand: 'Royal Canin (Pháp)', category: 'Thức ăn & Dinh dưỡng', price: 395000, originalPrice: 480000, discountPercent: '-18%', rating: 5.0, sold: 1890, image: 'https://images.unsplash.com/photo-1548767797-d8c844163c4c?auto=format&fit=crop&w=500&q=80', expressShip: true },
            { id: 3, name: 'Thức Ăn Hạt Orijen Original Biologically Appropriate', brand: 'Orijen (Canada)', category: 'Thức ăn & Dinh dưỡng', price: 890000, originalPrice: 1100000, discountPercent: '-20%', rating: 4.9, sold: 530, image: 'https://images.unsplash.com/photo-1568640347023-a616a30bc3bd?auto=format&fit=crop&w=500&q=80', expressShip: true },
            { id: 4, name: 'Combo 12 Lon Pate Monge Hạt Bổ Dưỡng Cho Chó (Ý)', brand: 'Monge (Italy)', category: 'Thức ăn & Dinh dưỡng', price: 420000, originalPrice: 520000, discountPercent: '-20%', rating: 4.8, sold: 1120, image: 'https://images.unsplash.com/photo-1601758228041-f3b2795255f1?auto=format&fit=crop&w=500&q=80', expressShip: true },
            { id: 5, name: 'Pate Ciao Churu Cá Ngừ & Sò Điệp Bổ Sung Nước Cho Mèo (Gói 20 Thanh)', brand: 'Inaba Ciao (Nhật)', category: 'Thức ăn & Dinh dưỡng', price: 215000, originalPrice: 280000, discountPercent: '-23%', rating: 5.0, sold: 3400, image: 'https://images.unsplash.com/photo-1533738363-b7f9aef128ce?auto=format&fit=crop&w=500&q=80', expressShip: true },
            { id: 6, name: 'Gel Dinh Dưỡng Bổ Sung Năng Lượng & Vitamin Nutri-plus Gel', brand: 'Virbac (Pháp)', category: 'Thức ăn & Dinh dưỡng', price: 295000, originalPrice: 350000, discountPercent: '-15%', rating: 5.0, sold: 2150, image: 'https://images.unsplash.com/photo-1548767797-d8c844163c4c?auto=format&fit=crop&w=500&q=80', expressShip: true },
            { id: 7, name: 'Cát Đậu Nành Tofu Cature Kháng Khuẩn Tự Nhiên (Hương Trà Xanh 6L)', brand: 'Cature (Mỹ)', category: 'Phụ kiện & Vệ sinh', price: 165000, originalPrice: 220000, discountPercent: '-25%', rating: 4.8, sold: 2890, image: 'https://images.unsplash.com/photo-1541781774459-bb2af2f05b55?auto=format&fit=crop&w=500&q=80', expressShip: true },
            { id: 8, name: 'Sữa Tắm Trị Nấm & Khử Mùi Hôi Cho Thú Cưng Davis Chlorhexidine 4%', brand: 'Davis (Mỹ)', category: 'Phụ kiện & Vệ sinh', price: 340000, originalPrice: 420000, discountPercent: '-20%', rating: 4.9, sold: 980, image: 'https://images.unsplash.com/photo-1535294435445-d7249524ef2e?auto=format&fit=crop&w=500&q=80', expressShip: true }
        ],
        selectedProductDetailId: 1,
        mainProductImage: 'https://images.unsplash.com/photo-1589924691995-400dc9ecc119?auto=format&fit=crop&w=800&q=80',
        productThumbnails: [
            'https://images.unsplash.com/photo-1589924691995-400dc9ecc119?auto=format&fit=crop&w=400&q=80',
            'https://images.unsplash.com/photo-1568640347023-a616a30bc3bd?auto=format&fit=crop&w=400&q=80',
            'https://images.unsplash.com/photo-1583511655857-d19b40a7a54e?auto=format&fit=crop&w=400&q=80',
            'https://images.unsplash.com/photo-1548767797-d8c844163c4c?auto=format&fit=crop&w=400&q=80'
        ],
        selectedWeight: '3kg',
        selectedFlavor: 'Vị Cá Hồi',
        productDetailQty: 1,
        productDetailTab: 'desc', // 'desc' | 'feeding' | 'reviews'
        reviewFilterPhotosOnly: false,
        productReviewsList: [
            {
                id: 1,
                author: 'Nguyễn Văn Minh',
                user: 'Nguyễn Văn Minh',
                avatar: 'https://images.unsplash.com/photo-1535713875002-d1d0cf377fde?auto=format&fit=crop&w=150&q=80',
                rating: 5,
                stars: [1, 2, 3, 4, 5],
                date: '25/10/2026',
                variant: '3kg - Vị Cá Hồi',
                comment: 'Hạt thơm ngậy, cún nhà mình rất thích. Lông mượt hơn rõ sau 2 tuần sử dụng. Giao hàng PetShip360 chỉ 1 tiếng là tới tận nhà!',
                photos: [
                    'https://images.unsplash.com/photo-1543466835-00a7907e9de1?auto=format&fit=crop&w=600&q=80',
                    'https://images.unsplash.com/photo-1583511655857-d19b40a7a54e?auto=format&fit=crop&w=600&q=80'
                ],
                photo: 'https://images.unsplash.com/photo-1543466835-00a7907e9de1?auto=format&fit=crop&w=600&q=80',
                verified: true,
                likes: 18,
                isLiked: false,
                showReplyInput: false,
                newReplyText: '',
                replies: [
                    {
                        author: 'PetCare360 Support',
                        isAdmin: true,
                        date: '25/10/2026',
                        content: 'Cảm ơn anh Minh đã tin tưởng lựa chọn PetCare360! Chúc bé cún luôn khỏe mạnh và năng động ạ.'
                    }
                ]
            },
            {
                id: 2,
                author: 'Trần Thị Thu Hà',
                user: 'Trần Thị Thu Hà',
                avatar: 'https://images.unsplash.com/photo-1494790108377-be9c29b29330?auto=format&fit=crop&w=150&q=80',
                rating: 5,
                stars: [1, 2, 3, 4, 5],
                date: '20/10/2026',
                variant: '1kg - Vị Thịt Bò',
                comment: 'Bao bì zip đóng kín bảo quản tốt. Viên hạt vừa miệng không bị vụn bở, bé ăn sạch bát!',
                photos: [
                    'https://images.unsplash.com/photo-1587300003388-59208cc962cb?auto=format&fit=crop&w=600&q=80'
                ],
                photo: 'https://images.unsplash.com/photo-1587300003388-59208cc962cb?auto=format&fit=crop&w=600&q=80',
                verified: true,
                likes: 12,
                isLiked: false,
                showReplyInput: false,
                newReplyText: '',
                replies: []
            },
            {
                id: 3,
                author: 'Lê Hoàng Nam',
                user: 'Lê Hoàng Nam',
                avatar: 'https://images.unsplash.com/photo-1570295999919-56ceb5ecca61?auto=format&fit=crop&w=150&q=80',
                rating: 4.8,
                stars: [1, 2, 3, 4, 5],
                date: '15/10/2026',
                variant: '10kg - Vị Cá Hồi',
                comment: 'Mua bao 10kg tiết kiệm được nhiều. Hàng chính hãng 100% có tem kiểm định y tế đầy đủ.',
                photos: [
                    'https://images.unsplash.com/photo-1548767797-d8c844163c4c?auto=format&fit=crop&w=600&q=80'
                ],
                photo: 'https://images.unsplash.com/photo-1548767797-d8c844163c4c?auto=format&fit=crop&w=600&q=80',
                verified: true,
                likes: 9,
                isLiked: false,
                showReplyInput: false,
                newReplyText: '',
                replies: []
            }
        ],

        // ==================== 2. DỊCH VỤ & PRICING MATRIX & BOOKING ====================
        servicePricingTab: 'grooming', // 'grooming' | 'hotel' | 'vaccine' | 'spa'
        
        // BẢNG GIÁ DỊCH VỤ THEO 3 ẢNH THỰC TẾ YÊU CẦU:
        // Ảnh 2: SERVICES PRICE LIST (Grooming & Spa + Dịch vụ lẻ + Gói tắm tháng)
        groomingPriceList: [
            { weight: '< 2kg', spa: 270000, grooming: 420000, shave: 350000 },
            { weight: '2kg-5kg', spa: 330000, grooming: 500000, shave: 420000 },
            { weight: '5kg-8kg', spa: 380000, grooming: 590000, shave: 500000 },
            { weight: '8kg-12kg', spa: 440000, grooming: 690000, shave: 570000 },
            { weight: '12kg-18kg', spa: 520000, grooming: 800000, shave: 660000 },
            { weight: '18kg-25kg', spa: 610000, grooming: 930000, shave: 770000 },
            { weight: '25kg-35kg', spa: 720000, grooming: 1100000, shave: 890000 },
            { weight: '> 35kg', spa: 850000, grooming: 1300000, shave: 1000000 }
        ],
        otherServicesList: [
            { name: 'Nail clip (Cắt móng)', price: '80.000 đ' },
            { name: 'Ear wash (Vệ sinh tai)', price: '60.000 đ' },
            { name: 'Brush teeth (Vệ sinh răng miệng)', price: '55.000 đ' },
            { name: 'Detangle depending on areas (Gỡ rối theo tình trạng)', price: '50.000 - 700.000 đ' },
            { name: 'Treatment shampoo (Tắm đặc trị ve, nấm/viêm da)', price: '50.000 đ' },
            { name: 'Surcharge for late check-in (Phụ thu sau 5PM)', price: '70.000 đ' }
        ],

        
        // Tiêm phòng & Khám tận nhà
        vaccinePriceList: [
            { name: 'Vắc-xin 7 Bệnh Toàn Diện Cho Chó (Pháp)', price: 350000, duration: '30 phút', desc: 'Khám sàng lọc lâm sàng miễn phí, tiêm bắp không đau, dán tem sổ tiêm y tế' },
            { name: 'Vắc-xin 4 Bệnh Nhập Khẩu Cho Mèo (Mỹ)', price: 380000, duration: '30 phút', desc: 'Phòng giảm bạch cầu, viêm mũi khí quản, Calicivirus và Chlamydia' },
            { name: 'Tiêm Phòng Bệnh Dại Rabies', price: 150000, duration: '15 phút', desc: 'Chứng nhận tiêm phòng dại hợp pháp theo quy định Chi cục Thú y' },
            { name: 'Home Visit Khám Tổng Quát & Lấy Máu Tại Nhà', price: 450000, duration: '45 - 60 phút', desc: 'Bác sĩ thú y đến tận nhà mang đầy đủ vali y tế chuyên dụng, không gây stress cho bé' },
            { name: 'Tẩy Giun Định Kỳ & Nhỏ Gáy Trị Ve Rận', price: 120000, duration: '15 phút', desc: 'Thuốc chính hãng ngoại nhập tiêu diệt sạch ve rận, giun đũa, giun móc' }
        ],
        pricingMatrixData: {
            grooming: [
                { name: 'Cắt Tỉa Lông & Tạo Kiểu Chuẩn Hàn', duration: '60 - 90 phút', steps: '5 bước: Vệ sinh tai móng, vắt tuyến hôi, tắm thảo dược, sấy ion âm, tạo phom', priceS: 250000, priceM: 350000, priceL: 480000, priceXL: 650000 },
                { name: 'Tắm Trị Liệu Trị Nấm & Viêm Da', duration: '45 - 60 phút', steps: '4 bước: Ngâm bồn dược thảo Davis 4%, sấy lạnh dịu nhẹ, xịt nano bạc', priceS: 220000, priceM: 300000, priceL: 420000, priceXL: 580000 },
                { name: 'Gói Spa Toàn Diện Thư Giãn Tinh Dầu', duration: '90 - 120 phút', steps: '7 bước chuyên sâu: Massage bấm huyệt, ngâm sục Jacuzzi, dưỡng lông tơ', priceS: 320000, priceM: 450000, priceL: 600000, priceXL: 790000 }
            ],
                        vaccine: [
                { name: 'Vắc-xin 7 Bệnh Nhập Khẩu Pháp', duration: '30 phút', steps: 'Khám sàng lọc lâm sàng miễn phí, đo thân nhiệt, tiêm bắp không đau, dán tem sổ', priceS: 220000, priceM: 220000, priceL: 220000, priceXL: 220000 },
                { name: 'Home Visit Khám & Tiêm Tận Nhà', duration: '45 phút', steps: 'Bác sĩ thú y mang vali dụng cụ chuyên khoa đến nhà, cấp sổ theo dõi điện tử', priceS: 350000, priceM: 380000, priceL: 420000, priceXL: 480000 },
                { name: 'Xét Nghiệm Máu 18 Chỉ Số Nhanh', duration: '20 phút', steps: 'Lấy máu xét nghiệm máy tự động Mindray, trả kết quả & phác đồ dinh dưỡng', priceS: 450000, priceM: 450000, priceL: 450000, priceXL: 450000 }
            ]
        },
        serviceBookingForm: {
            serviceName: 'Gói Spa & Grooming Cắt Tỉa Lông Toàn Diện',
            petId: 1,
            branch: 'Cơ sở Chính: 88 Nguyễn Thị Minh Khai, Quận 1, TPHCM',
            date: '2026-10-28',
            slot: '09:30',
            timeSlot: '09:30',
            hotelCheckInDate: '2026-10-28',
            hotelCheckOutDate: '2026-10-29',
            hotelCheckInTime: '09:00',
            hotelCheckOutTime: '17:00',
            slots: [
                { time: '08:30', status: 'available', label: 'Còn rảnh' },
                { time: '09:30', status: 'available', label: 'Còn rảnh' },
                { time: '10:30', status: 'full', label: 'Đã đầy' },
                { time: '14:00', status: 'available', label: 'Còn rảnh' },
                { time: '15:30', status: 'available', label: 'Còn rảnh' },
                { time: '17:00', status: 'full', label: 'Đã đầy' },
                { time: '18:30', status: 'available', label: 'Còn rảnh' }
            ],
            addons: ['massage'],
            needPetShip: true,
            petShip: true,
            petShipPickupTime: '08:30 - 09:30',
            petShipDropoffTime: '16:30 - 17:30',
            petShipCommitment: false,
            notes: 'Bé sợ tiếng máy sấy to, có tiền sử da mẫn cảm (Dị ứng xà phòng thơm).',
            specialNotes: 'Bé sợ tiếng máy sấy to, có tiền sử da mẫn cảm (Dị ứng xà phòng thơm).',
            petShipAddress: '88 Nguyễn Thị Minh Khai, Quận 1, TP.HCM'
        },

        // ==================== 3. POPUP MODAL THÔNG TIN CHI TIẾT THÚ CƯNG (800PX) ====================
        showPetBookingDetailModal: false,
        petBookingDetail: {
            petId: 1,
            name: 'Bơ',
            species: 'Chó',
            breed: 'Corgi Vàng Trắng',
            age: '2 tuổi',
            gender: 'Đực',
            isNeutered: true,
            weight: 5.8,
            suggestedCage: 'Size M (Phù hợp cún 5-10kg, chuồng 80x60x70cm)',
            isVaccinated: true,
            vaccinePhoto: 'https://images.unsplash.com/photo-1576201836106-db1758fd1c97?auto=format&fit=crop&w=400&q=80',
            conditions: 'Không có tiền sử bệnh nền mãn tính',
            allergies: 'Dị ứng hạt ngũ cốc độn, mẫn cảm hải sản',
            medicines: 'Viên uống bổ sung canxi (08:00 sáng sau ăn)',
            dietChoice: 'hotel', // 'self' | 'hotel'
            hygieneHabit: 'walk', // 'tray' | 'pad' | 'walk'
            personalityTags: ['Hòa đồng', 'Sợ tiếng sấy'],
            checkIn: '2026-10-28T09:00',
            checkOut: '2026-10-29T17:00',
            specialStaffNotes: 'Bé ăn chậm, nhớ xoa đầu khen ngợi khi bé ăn hết bát.'
        },

        // ==================== 4. PETSHARE360 SOCIAL FEED ====================
        socialNotificationsOpen: false,
        activeMenuTab: 'general_feed', // 'general_feed' | 'my_posts' | 'vet_tips' | 'pet_streak'
        get socialActiveMenu() { return this.activeMenuTab; },
        set socialActiveMenu(v) { this.activeMenuTab = v; },

        newPostText: '',
        newPostMedia: '',
        newPostMediaList: [],
        newPostPetId: 1,
        selectedTaggedPet: null,
        tagPetPopoverOpen: false,
        emojiPickerOpen: false,
        openPostOptionsId: null,
        openShareMenuPostId: null,
        feedVisibleCount: 3,
        isLoadingMorePosts: false,
        showLightboxModal: false,
        lightboxImages: [],
        lightboxActiveIndex: 0,
        quickCommentText: {},
        toastNotification: { show: false, message: '' },
        streakDays: 12,

        // Checklist chăm sóc hàng ngày của Streak
        streakChecklist: [
            { id: 1, title: 'Cho bé ăn đúng giờ & định lượng hạt dinh dưỡng', time: '07:30 AM', points: 15, completed: true, icon: 'fa-bowl-food', color: 'text-amber-500' },
            { id: 2, title: 'Dắt bé đi dạo công viên & vận động 30 phút', time: '05:30 PM', points: 30, completed: false, icon: 'fa-person-walking-with-cane', color: 'text-emerald-500' },
            { id: 3, title: 'Thay nước sạch khử khuẩn & bổ sung men vi sinh', time: '12:00 PM', points: 15, completed: true, icon: 'fa-droplet', color: 'text-blue-500' },
            { id: 4, title: 'Chải lông massage & kiểm tra vệ sinh mắt, tai, kẽ móng', time: '08:00 PM', points: 20, completed: false, icon: 'fa-soap', color: 'text-purple-500' }
        ],

        // Lịch check-in tuần
        streakDaysOfWeek: [
            { day: 'T2', date: '21/10', done: true },
            { day: 'T3', date: '22/10', done: true },
            { day: 'T4', date: '23/10', done: true },
            { day: 'T5', date: '24/10', done: true },
            { day: 'T6', date: '25/10', done: true },
            { day: 'T7', date: '26/10', done: true, today: true },
            { day: 'CN', date: '27/10', done: false }
        ],

        // Bộ sưu tập huy hiệu Streak
        streakBadges: [
            { id: 1, name: 'Sen Chuyên Cần', desc: 'Duy trì chăm sóc 7 ngày liên tục', icon: 'fa-medal', color: 'from-amber-400 to-orange-500', unlocked: true },
            { id: 2, name: 'Bậc Thầy Đi Dạo', desc: 'Dắt cún đi dạo tích lũy > 10km', icon: 'fa-person-walking', color: 'from-emerald-400 to-teal-500', unlocked: true },
            { id: 3, name: 'Bác Sĩ Tại Gia', desc: 'Cập nhật sổ sức khỏe & tiêm phòng chuẩn lịch', icon: 'fa-user-doctor', color: 'from-blue-400 to-indigo-500', unlocked: true },
            { id: 4, name: 'Sen Vàng Huyền Thoại', desc: 'Chuỗi Streak chạm mốc 30 ngày', icon: 'fa-crown', color: 'from-purple-400 to-pink-500', unlocked: false, progress: '12/30' }
        ],

        get userPets() {
            return this.pets || [];
        },

        // Bộ lọc bài viết theo activeMenuTab (general_feed, my_posts, vet_tips)
        get filteredSocialPosts() {
            const all = this.socialPosts || [];
            const tab = this.activeMenuTab || 'general_feed';
            const currentUserId = this.customerProfile?.id || 1;
            const currentUserName = this.customerProfile?.name || 'Nguyễn Phương Thảo';

            if (tab === 'my_posts') {
                return all.filter(p => p.authorId === currentUserId || p.author === currentUserName || p.author === 'Nguyễn Hoàng Giang');
            }
            if (tab === 'vet_tips') {
                return all.filter(p => p.isVet === true || p.tag === 'vet' || (p.author && p.author.startsWith('Bs.')) || p.badge === 'Bác sĩ Thú y');
            }
            // default: general_feed
            return all;
        },

        // Bài viết hiển thị (có cắt theo feedVisibleCount đối với general_feed)
        get visibleSocialPosts() {
            if (this.activeMenuTab === 'general_feed') {
                return this.filteredSocialPosts.slice(0, this.feedVisibleCount);
            }
            return this.filteredSocialPosts;
        },

        socialNotifications: [
            { id: 1, user: 'Bs. Trần Thu Hà', avatar: 'https://images.unsplash.com/photo-1559839734-2b71ea197ec2?auto=format&fit=crop&w=150&q=80', text: 'đã trả lời bình luận của bạn trong bài viết về Dinh dưỡng cho Corgi', time: '10 phút trước', read: false },
            { id: 2, user: 'Hoàng Minh Đức', avatar: 'https://images.unsplash.com/photo-1507003211169-0a1dd7228f2d?auto=format&fit=crop&w=150&q=80', text: 'đã thả tim bài đăng của bạn', time: '35 phút trước', read: false },
            { id: 3, user: 'Lê Thị Mai', avatar: 'https://images.unsplash.com/photo-1494790108377-be9c29b29330?auto=format&fit=crop&w=150&q=80', text: 'đã nhắc đến bạn trong một bình luận: #PoodleSàiGòn', time: '2 giờ trước', read: true }
        ],

        socialPosts: [
            {
                id: 1,
                authorId: 1,
                author: 'Nguyễn Phương Thảo',
                petName: 'Bơ (Butter)',
                breed: 'Corgi Vàng Trắng',
                avatar: 'https://images.unsplash.com/photo-1534528741775-53994a69daeb?auto=format&fit=crop&w=150&q=80',
                time: '15 phút trước',
                content: 'Hôm nay dẫn bé Bơ đi spa tạo phom mông trái tim tại PetCare360 về cưng xỉu luôn mọi người ơi! Các bác sĩ và KTV siêu nhẹ nhàng, bé về thơm tho không hề bị stress #PoodleSàiGòn #CorgiĐángYêu #KinhNghiệmTắmPet',
                images: [
                    'https://images.unsplash.com/photo-1548199973-03cce0bbc87b?auto=format&fit=crop&w=600&q=80',
                    'https://images.unsplash.com/photo-1601758228041-f3b2795255f1?auto=format&fit=crop&w=600&q=80'
                ],
                likes: 42,
                isLiked: false,
                isSaved: false,
                likeAnimating: false,
                shares: 6,
                comments: [
                    { id: 1, user: 'Bs. Trần Thu Hà', avatar: 'https://images.unsplash.com/photo-1559839734-2b71ea197ec2?auto=format&fit=crop&w=150&q=80', text: 'Bé Bơ hợp tác lắm nè mẹ Thảo ơi, chúc bé luôn khỏe mạnh nhé!', time: '10 phút trước' },
                    { id: 2, user: 'Hoàng Minh Đức', avatar: 'https://images.unsplash.com/photo-1507003211169-0a1dd7228f2d?auto=format&fit=crop&w=150&q=80', text: 'Nhìn quả mông tròn xoe mê quá bạn!', time: '5 phút trước' }
                ]
            },
            {
                id: 2,
                authorId: 2,
                author: 'Lê Thị Mai',
                petName: 'Bé Lu',
                breed: 'Poodle Nâu Đỏ',
                avatar: 'https://images.unsplash.com/photo-1494790108377-be9c29b29330?auto=format&fit=crop&w=150&q=80',
                time: '2 giờ trước',
                content: 'Góc chia sẻ kinh nghiệm cho các sen có pet hay kén ăn: Mình đổi sang hạt Royal Canin kết hợp pate cá hồi sấy lạnh của PetCare360 được 1 tuần nay, trộm vía Lu ăn hết vèo không chừa một hạt! #MẹoChămSóc #PoodleSàiGòn',
                images: [
                    'https://images.unsplash.com/photo-1583511655857-d19b40a7a54e?auto=format&fit=crop&w=600&q=80'
                ],
                likes: 68,
                isLiked: true,
                isSaved: false,
                likeAnimating: false,
                shares: 11,
                comments: [
                    { id: 1, user: 'Phạm Quỳnh Anh', avatar: 'https://images.unsplash.com/photo-1544005313-94ddf0286df2?auto=format&fit=crop&w=150&q=80', text: 'Dòng này hạt mềm vừa răng cún nhỏ, bé nhà mình cũng mê tít!', time: '1 giờ trước' }
                ]
            },
            {
                id: 3,
                authorId: 101,
                isVet: true,
                badge: 'Bác sĩ Thú y',
                author: 'Bs. Trần Thu Hà (Chuyên khoa Dinh dưỡng & Da liễu)',
                petName: 'PetCare360 Clinic',
                breed: 'Bác Sĩ Thú Y',
                avatar: 'https://images.unsplash.com/photo-1559839734-2b71ea197ec2?auto=format&fit=crop&w=150&q=80',
                time: '3 giờ trước',
                content: `🩺 [MẸO BÁC SĨ] Hướng dẫn bổ sung men vi sinh và canxi chuẩn y khoa cho cún mèo giai đoạn dưới 1 tuổi:
1. Tuyệt đối không cho uống sữa bò tươi thông thường vì hầu hết thú cưng không dung nạp lactose, dễ gây viêm ruột.
2. Bổ sung men vi sinh probiotic cách bữa ăn chính 30 phút để kích thích hệ miễn dịch đường ruột tối ưu.
3. Canxi nano chỉ nên bổ sung theo cân nặng chuẩn và có chỉ định của bác sĩ thú y để tránh nguy cơ vôi hóa xương sớm.
#CẩmNangBácSĩ #DinhDưỡngThúCưng #SứcKhỏePet #PetCareClinic`,
                images: [
                    'https://images.unsplash.com/photo-1583337130417-3346a1be7dee?auto=format&fit=crop&w=600&q=80'
                ],
                likes: 184,
                isLiked: false,
                isSaved: true,
                likeAnimating: false,
                shares: 42,
                comments: [
                    { id: 1, user: 'Nguyễn Phương Thảo', avatar: 'https://images.unsplash.com/photo-1534528741775-53994a69daeb?auto=format&fit=crop&w=150&q=80', text: 'Cảm ơn bác sĩ Hà đã chia sẻ bài viết rất hữu ích cho các sen ạ! ❤️', time: '1 giờ trước' }
                ]
            },
            {
                id: 4,
                authorId: 3,
                author: 'Hoàng Minh Đức',
                petName: 'Bông Lan',
                breed: 'Mèo Anh Lông Ngắn',
                avatar: 'https://images.unsplash.com/photo-1507003211169-0a1dd7228f2d?auto=format&fit=crop&w=150&q=80',
                time: '4 giờ trước',
                content: 'Gửi Bông Lan ở Pet Hotel 5 sao 3 ngày đi công tác mà nhìn camera live stream thấy bé được nằm phòng điều hòa chơi cầu trượt VIP sướng hơn ở nhà nữa haha #MèoAnhLôngNgắn #PetHotel5Sao',
                images: [
                    'https://images.unsplash.com/photo-1514888286974-6c03e2ca1dba?auto=format&fit=crop&w=600&q=80',
                    'https://images.unsplash.com/photo-1533738363-b7f9aef128ce?auto=format&fit=crop&w=600&q=80'
                ],
                likes: 95,
                isLiked: false,
                isSaved: false,
                likeAnimating: false,
                shares: 14,
                comments: []
            },
            {
                id: 5,
                authorId: 102,
                isVet: true,
                badge: 'Bác sĩ Thú y',
                author: 'Bs. Lê Văn Minh (Bác sĩ Trưởng khoa Tiêm chủng)',
                petName: 'PetCare360 Clinic',
                breed: 'Bác Sĩ Thú Y',
                avatar: 'https://images.unsplash.com/photo-1622253692010-333f2da6031d?auto=format&fit=crop&w=150&q=80',
                time: '6 giờ trước',
                content: `💉 [LỊCH TIÊM CHỦNG] Lịch tiêm nhắc lại hàng năm cho chó (Vaccine 7 bệnh) và mèo (Vaccine 4 bệnh):
- Kháng thể vaccine sẽ suy giảm sau 11-12 tháng, do đó việc tiêm nhắc đúng hạn là bắt buộc để bảo vệ bé khỏi các bệnh hiểm nghèo như Care, Parvo, Dại và Giảm bạch cầu.
- Trước ngày tiêm: Bé cần khỏe mạnh, ăn uống bình thường và được tẩy giun trước 5-7 ngày.
- Hãy đặt lịch tiêm chủng tại nhà trên PetCare360 để bé không phải di chuyển xa nhé!
#TiêmPhòngThúCưng #VaccinePet #BácSĩThúY #PetCare360`,
                images: [
                    'https://images.unsplash.com/photo-1576201836106-db1758fd1c97?auto=format&fit=crop&w=600&q=80'
                ],
                likes: 142,
                isLiked: false,
                isSaved: false,
                likeAnimating: false,
                shares: 28,
                comments: []
            },
            {
                id: 6,
                authorId: 4,
                author: 'Trần Bảo Ngọc',
                petName: 'Milo',
                breed: 'Golden Retriever',
                avatar: 'https://images.unsplash.com/photo-1544005313-94ddf0286df2?auto=format&fit=crop&w=150&q=80',
                time: '8 giờ trước',
                content: 'Chiều chủ nhật cho Milo ra bãi cỏ vận động của PetCare360 chạy nhảy tưng bừng. Cậu chàng kết bạn được với cả hội Corgi và Samoyed, quẩy nhiệt tình về ngủ khò khò luôn 🐶⚽ #GoldenRetriever #PetCare360 #CuốiTuầnCùngPet',
                images: [
                    'https://images.unsplash.com/photo-1552053831-71594a27632d?auto=format&fit=crop&w=600&q=80',
                    'https://images.unsplash.com/photo-1537151608828-ea2b11777ee8?auto=format&fit=crop&w=600&q=80'
                ],
                likes: 112,
                isLiked: false,
                isSaved: false,
                likeAnimating: false,
                shares: 18,
                comments: []
            },
            {
                id: 7,
                authorId: 1,
                author: 'Nguyễn Phương Thảo',
                petName: 'Bơ (Butter)',
                breed: 'Corgi Vàng Trắng',
                avatar: 'https://images.unsplash.com/photo-1534528741775-53994a69daeb?auto=format&fit=crop&w=150&q=80',
                time: '1 ngày trước',
                content: 'Hôm nay Bơ đạt chuỗi 12 ngày streak dắt đi dạo 30 phút mỗi ngày rồi nè các sen! Trộm vía dạo này bớt tăng động phá phách hẳn, chân tay săn chắc tròn lẳn cưng xỉu 🐾❤️ #StreakChămPet #CorgiButter #PetCare360',
                images: [
                    'https://images.unsplash.com/photo-1601758228041-f3b2795255f1?auto=format&fit=crop&w=600&q=80'
                ],
                likes: 76,
                isLiked: true,
                isSaved: false,
                likeAnimating: false,
                shares: 15,
                comments: []
            },
            {
                id: 8,
                authorId: 6,
                author: 'Vũ Anh Tuấn',
                petName: 'Bắp & Bơ',
                breed: 'Mèo Tai Cụp Scottish',
                avatar: 'https://images.unsplash.com/photo-1500648767791-00dcc994a43e?auto=format&fit=crop&w=150&q=80',
                time: '2 ngày trước',
                content: 'Hai đứa nhỏ sinh đôi Bắp & Bơ lần đầu thử pate cá ngừ phô mai của PetCare360, ăn tranh nhau đến mức liếm sạch cả đĩa. Sen nào có mèo biếng ăn thì highly recommend thử nha! 🥣🧀 #MèoTaiCụp #ScottishFold #PateMèo',
                images: [
                    'https://images.unsplash.com/photo-1574158622682-e40e69881006?auto=format&fit=crop&w=600&q=80',
                    'https://images.unsplash.com/photo-1561948955-570b270e7c36?auto=format&fit=crop&w=600&q=80'
                ],
                likes: 87,
                isLiked: false,
                isSaved: false,
                likeAnimating: false,
                shares: 9,
                comments: []
            },
            {
                id: 9,
                authorId: 103,
                isVet: true,
                badge: 'Bác sĩ Thú y',
                author: 'BS. Vũ Mai Anh (Chuyên khoa Cấp cứu Thú y)',
                petName: 'PetCare360 Clinic',
                breed: 'Bác Sĩ Thú Y',
                avatar: 'https://images.unsplash.com/photo-1594824813583-9b2f6efd559a?auto=format&fit=crop&w=150&q=80',
                time: '1 giờ trước',
                content: '🚨 [CẨM NANG KHẨN CẤP] Cách sơ cứu hạ thân nhiệt cho thú cưng vào mùa nóng: Khi thời tiết nắng gắt vượt 35°C, chó mèo rất dễ bị sốc nhiệt (Heatstroke) do không có tuyến mồ hôi dưới da. Nắm vững các bước sơ cứu tức thì: 1. Di chuyển vào bóng râm mát. 2. Làm mát từ từ bằng khăn thấm nước mát. 3. Cấp ẩm nhẹ nhàng vào môi lưỡi. 4. Liên hệ hotline Cấp Cứu PetCare360 24/7 (1900 6868)! #HạThânNhiệt #SơCứuThúCưng #SốcNhiệtMùaNóng #BácSĩThúY #PetCare360',
                images: [
                    'https://images.unsplash.com/photo-1548767797-d8c844163c4c?auto=format&fit=crop&w=800&q=80'
                ],
                likes: 248,
                isLiked: false,
                isSaved: true,
                likeAnimating: false,
                shares: 65,
                comments: [
                    { id: 1, user: 'Nguyễn Phương Thảo', avatar: 'https://images.unsplash.com/photo-1534528741775-53994a69daeb?auto=format&fit=crop&w=150&q=80', text: 'Kiến thức rất bổ ích và kịp thời cho mùa hè Sài Gòn, cảm ơn BS Mai Anh nhiều ạ! ❤️', time: '45 phút trước' }
                ]
            }
        ],

        // ==================== 5. PETSHOW360 CAMERA LIVE ====================
        hasActiveLiveOrder: true,
        activeLiveZone: 'dog', // 'dog' | 'cat' | 'play'
        liveCameraAngle: 0,
        isLiveFullscreen: false,
        dailyCareTimeline: [
            { time: '08:00 AM', status: 'completed', title: 'Cho ăn sáng (Hạt Royal Canin 50g)', staff: 'KTV. Nguyễn Lan', photo: 'https://images.unsplash.com/photo-1589924691995-400dc9ecc119?auto=format&fit=crop&w=400&q=80' },
            { time: '10:00 AM', status: 'completed', title: 'Dắt đi dạo khu sân cỏ & Vệ sinh', staff: 'KTV. Trần Nam', photo: 'https://images.unsplash.com/photo-1601758228041-f3b2795255f1?auto=format&fit=crop&w=400&q=80' },
            { time: '02:00 PM', status: 'in_progress', title: 'Tắm sấy dưỡng lông & Cắt tỉa móng', staff: 'BS. Lê Minh', photo: 'https://images.unsplash.com/photo-1516734212186-a967f81ad0d7?auto=format&fit=crop&w=400&q=80' },
            { time: '05:00 PM', status: 'pending', title: 'Cho ăn tối & Vệ sinh buồng ngủ', staff: 'KTV. Nguyễn Lan', photo: '' }
        ],

        // ==================== 6. ĐƠN HÀNG DASHBOARD & ACTIONS ====================
        orderFilterStatus: 'all', // 'all' | 'pending' | 'packing' | 'shipping' | 'delivered' | 'cancelled'
        selectedOrderForDetail: null,
        activeOrderSummary: null,
        showOrderSummaryModal: false,
        showReviewModal: false,
        reviewOrderData: { orderId: null, productName: '', rating: 5, comment: '', photos: [] },
        showRefundModal: false,
        refundOrderData: { orderId: null, reason: 'Sản phẩm lỗi/hư hỏng khi vận chuyển', details: '', evidence: '' },
        showPODModal: false,
        currentPOD: { photo: '', shipper: '', phone: '', time: '' },
        customerOrdersEnhanced: [
            {
                id: 'ORD-8891',
                orderCode: '#157817',
                date: '27/10/2026',
                status: 'shipping',
                statusText: 'Đang giao hàng',
                badgeColor: 'bg-indigo-100 text-indigo-800 border-indigo-200',
                paymentMethod: 'COD - Tiền mặt khi nhận hàng',
                paymentStatus: 'Chờ thanh toán khi nhận',
                shipper: { name: 'Nguyễn Văn Hùng', phone: '0988 777 666' },
                recipient: { name: 'Nguyễn Hoàng Giang', phone: '0909 123 456', address: '125 Hoàng Quốc Việt, P. Nghĩa Đô, Q. Cầu Giấy, Hà Nội' },
                items: [
                    { name: 'Thức Ăn Hạt Royal Canin Mini Adult (Chó Nhỏ)',
                species: 'Chó',
                productType: 'Thức ăn hạt',
                brandName: 'Royal Canin',
                originalPrice: 420000,
                discountPercent: '-15%',
                expressShip: true, variant: '3kg - Vị Cá Hồi', qty: 1, price: 520000, img: 'https://images.unsplash.com/photo-1589924691995-400dc9ecc119?auto=format&fit=crop&w=200&q=80', image: 'https://images.unsplash.com/photo-1589924691995-400dc9ecc119?auto=format&fit=crop&w=200&q=80' },
                    { name: 'Gel Dinh Dưỡng Nutri-plus Gel', variant: 'Tuýp 120g', qty: 1, price: 165000, img: 'https://images.unsplash.com/photo-1583337130417-3346a1be7dee?auto=format&fit=crop&w=200&q=80', image: 'https://images.unsplash.com/photo-1583337130417-3346a1be7dee?auto=format&fit=crop&w=200&q=80' }
                ],
                subtotal: 685000,
                shippingFee: 35000,
                discount: 0,
                total: 720000
            },
            {
                id: 'ORD-8892',
                orderCode: '#157642',
                date: '24/10/2026',
                status: 'delivered',
                statusText: 'Đã giao / Hoàn thành',
                badgeColor: 'bg-emerald-100 text-emerald-800 border-emerald-200',
                paymentMethod: 'Chuyển khoản VietQR',
                paymentStatus: 'Đã thanh toán',
                shipper: { name: 'Trần Thanh Phong', phone: '0912 345 678' },
                podPhoto: 'https://images.unsplash.com/photo-1549465220-1a8b9238cd48?auto=format&fit=crop&w=600&q=80',
                recipient: { name: 'Nguyễn Hoàng Giang', phone: '0909 123 456', address: '125 Hoàng Quốc Việt, P. Nghĩa Đô, Q. Cầu Giấy, Hà Nội' },
                items: [
                    { name: 'Cát Đậu Nành Tofu Cature Kháng Khuẩn Tự Nhiên', variant: 'Hương Trà Xanh 6L', qty: 2, price: 145000, img: 'https://images.unsplash.com/photo-1518791841217-8f162f1e1131?auto=format&fit=crop&w=200&q=80', image: 'https://images.unsplash.com/photo-1518791841217-8f162f1e1131?auto=format&fit=crop&w=200&q=80' },
                    { name: 'Sữa Tắm Trị Nấm Davis 4%', variant: 'Chai 355ml', qty: 1, price: 235000, img: 'https://images.unsplash.com/photo-1584308666744-24d5c474f2ae?auto=format&fit=crop&w=200&q=80', image: 'https://images.unsplash.com/photo-1584308666744-24d5c474f2ae?auto=format&fit=crop&w=200&q=80' }
                ],
                subtotal: 525000,
                shippingFee: 0,
                discount: 0,
                total: 525000
            },
            {
                id: 'ORD-8893',
                orderCode: '#157520',
                date: '22/10/2026',
                status: 'packing',
                statusText: 'Đang đóng gói',
                badgeColor: 'bg-blue-100 text-blue-800 border-blue-200',
                paymentMethod: 'Ví điện tử MoMo',
                paymentStatus: 'Đã thanh toán',
                recipient: { name: 'Nguyễn Hoàng Giang', phone: '0909 123 456', address: '125 Hoàng Quốc Việt, Cầu Giấy, Hà Nội' },
                items: [
                    { name: 'Thức Ăn Hạt Orijen Original Biologically Appropriate',
                species: 'Chó',
                productType: 'Thức ăn hạt',
                brandName: 'Orijen',
                originalPrice: 1100000,
                discountPercent: '-20%',
                expressShip: true, variant: '3kg - Vị Gà & Cá', qty: 1, price: 680000, img: 'https://images.unsplash.com/photo-1608408891486-e547372c3d82?auto=format&fit=crop&w=200&q=80', image: 'https://images.unsplash.com/photo-1608408891486-e547372c3d82?auto=format&fit=crop&w=200&q=80' }
                ],
                subtotal: 680000,
                shippingFee: 0,
                discount: 0,
                total: 680000
            },
            {
                id: 'ORD-8894',
                orderCode: '#157401',
                date: '18/10/2026',
                status: 'pending',
                statusText: 'Chờ xác nhận',
                badgeColor: 'bg-amber-100 text-amber-800 border-amber-200',
                paymentMethod: 'Chuyển khoản VietQR',
                paymentStatus: 'Đã thanh toán',
                recipient: { name: 'Nguyễn Hoàng Giang', phone: '0909 123 456', address: 'Chi nhánh Quận 7 (Tiếp nhận tại viện)' },
                items: [
                    { name: 'Gói Spa & Grooming Cắt Tỉa Lông Toàn Diện', variant: 'Bé Bơ (Corgi 5.8kg)', qty: 1, price: 350000, img: 'https://images.unsplash.com/photo-1516734212186-a967f81ad0d7?auto=format&fit=crop&w=200&q=80', image: 'https://images.unsplash.com/photo-1516734212186-a967f81ad0d7?auto=format&fit=crop&w=200&q=80' }
                ],
                subtotal: 350000,
                shippingFee: 0,
                discount: 0,
                total: 350000
            }
        ],

        // ==================== 7. GIỎ HÀNG 5 BƯỚC (MIXED CART & VOUCHER WALLET) ====================
        cartStep: 1, // 1: Giỏ hàng, 2: Giao hàng, 3: Thanh toán, 4: Thành công / Giữ kho, 5: Lịch sử đơn hàng
        cartNotes: '',
        couponCode: '',
        discountAmount: 0,
        deliveryMethod: 'door', // 'door' | 'store'
        baseShippingFee: 35000,
        checkoutShippingForm: {
            country: 'Việt Nam',
            name: 'Nguyễn Hoàng Giang',
            phone: '0909123456',
            address: '125 Hoàng Quốc Việt',
            city: 'TP. Hồ Chí Minh',
            district: 'Quận 1',
            ward: 'Phường Đa Kao',
            notes: '',
            touched: {
                name: false,
                phone: false,
                address: false,
                city: false,
                district: false,
                ward: false
            }
        },
        vnProvinces: [
            {
                name: 'TP. Hồ Chí Minh',
                districts: [
                    { name: 'Quận 1', wards: ['Phường Bến Nghé', 'Phường Bến Thành', 'Phường Đa Kao', 'Phường Tân Định', 'Phường Nguyễn Thái Bình', 'Phường Phạm Ngũ Lão', 'Phường Cầu Kho', 'Phường Cầu Ông Lãnh', 'Phường Cô Giang', 'Phường Nguyễn Cư Trinh'] },
                    { name: 'Quận 3', wards: ['Phường Võ Thị Sáu', 'Phường 1', 'Phường 2', 'Phường 3', 'Phường 4', 'Phường 5', 'Phường 9', 'Phường 10', 'Phường 11', 'Phường 12', 'Phường 14'] },
                    { name: 'Quận 4', wards: ['Phường 1', 'Phường 2', 'Phường 3', 'Phường 4', 'Phường 6', 'Phường 8', 'Phường 9', 'Phường 10', 'Phường 13', 'Phường 14', 'Phường 15', 'Phường 16', 'Phường 18'] },
                    { name: 'Quận 5', wards: ['Phường 1', 'Phường 2', 'Phường 3', 'Phường 4', 'Phường 5', 'Phường 6', 'Phường 7', 'Phường 8', 'Phường 9', 'Phường 10', 'Phường 11', 'Phường 12', 'Phường 13', 'Phường 14'] },
                    { name: 'Quận 6', wards: ['Phường 1', 'Phường 2', 'Phường 3', 'Phường 4', 'Phường 5', 'Phường 6', 'Phường 7', 'Phường 8', 'Phường 9', 'Phường 10', 'Phường 11', 'Phường 12', 'Phường 13', 'Phường 14'] },
                    { name: 'Quận 7', wards: ['Phường Tân Phong', 'Phường Tân Quy', 'Phường Phú Mỹ', 'Phường Tân Thuận Đông', 'Phường Tân Thuận Tây', 'Phường Tân Kiểng', 'Phường Tân Hưng', 'Phường Bình Thuận', 'Phường Phú Thuận', 'Phường Tân Phú'] },
                    { name: 'Quận 8', wards: ['Phường 1', 'Phường 2', 'Phường 3', 'Phường 4', 'Phường 5', 'Phường 6', 'Phường 7', 'Phường 8', 'Phường 9', 'Phường 10', 'Phường 11', 'Phường 12', 'Phường 13', 'Phường 14', 'Phường 15', 'Phường 16'] },
                    { name: 'Quận 10', wards: ['Phường 1', 'Phường 2', 'Phường 4', 'Phường 5', 'Phường 6', 'Phường 7', 'Phường 8', 'Phường 9', 'Phường 10', 'Phường 11', 'Phường 12', 'Phường 13', 'Phường 14', 'Phường 15'] },
                    { name: 'Quận 11', wards: ['Phường 1', 'Phường 2', 'Phường 3', 'Phường 4', 'Phường 5', 'Phường 6', 'Phường 7', 'Phường 8', 'Phường 9', 'Phường 10', 'Phường 11', 'Phường 12', 'Phường 13', 'Phường 14', 'Phường 15', 'Phường 16'] },
                    { name: 'Quận 12', wards: ['Phường Tân Chánh Hiệp', 'Phường Tân Thới Hiệp', 'Phường Thạnh Lộc', 'Phường Thạnh Xuân', 'Phường Thới An', 'Phường An Phú Đông', 'Phường Hiệp Thành', 'Phường Đông Hưng Thuận', 'Phường Tân Hưng Thuận', 'Phường Trung Mỹ Tây', 'Phường Tân Thới Nhất'] },
                    { name: 'Bình Thạnh', wards: ['Phường 1', 'Phường 2', 'Phường 3', 'Phường 5', 'Phường 6', 'Phường 7', 'Phường 11', 'Phường 12', 'Phường 13', 'Phường 14', 'Phường 15', 'Phường 17', 'Phường 19', 'Phường 21', 'Phường 22', 'Phường 24', 'Phường 25', 'Phường 26', 'Phường 27', 'Phường 28'] },
                    { name: 'Phú Nhuận', wards: ['Phường 1', 'Phường 2', 'Phường 3', 'Phường 4', 'Phường 5', 'Phường 7', 'Phường 8', 'Phường 9', 'Phường 10', 'Phường 11', 'Phường 13', 'Phường 15', 'Phường 17'] },
                    { name: 'Gò Vấp', wards: ['Phường 1', 'Phường 3', 'Phường 4', 'Phường 5', 'Phường 6', 'Phường 7', 'Phường 8', 'Phường 9', 'Phường 10', 'Phường 11', 'Phường 12', 'Phường 13', 'Phường 14', 'Phường 15', 'Phường 16', 'Phường 17'] },
                    { name: 'Tân Bình', wards: ['Phường 1', 'Phường 2', 'Phường 3', 'Phường 4', 'Phường 5', 'Phường 6', 'Phường 7', 'Phường 8', 'Phường 9', 'Phường 10', 'Phường 11', 'Phường 12', 'Phường 13', 'Phường 14', 'Phường 15'] },
                    { name: 'Tân Phú', wards: ['Phường Hiệp Tân', 'Phường Hòa Thạnh', 'Phường Phú Thạnh', 'Phường Phú Thọ Hòa', 'Phường Phú Trung', 'Phường Sơn Kỳ', 'Phường Tân Quý', 'Phường Tân Sơn Nhì', 'Phường Tân Thành', 'Phường Tân Thới Hòa', 'Phường Tây Thạnh'] },
                    { name: 'Bình Tân', wards: ['Phường An Lạc', 'Phường An Lạc A', 'Phường Bình Hưng Hòa', 'Phường Bình Hưng Hòa A', 'Phường Bình Hưng Hòa B', 'Phường Bình Trị Đông', 'Phường Bình Trị Đông A', 'Phường Bình Trị Đông B', 'Phường Tân Tạo', 'Phường Tân Tạo A'] },
                    { name: 'TP. Thủ Đức', wards: ['Phường Thảo Điền', 'Phường An Phú', 'Phường An Khánh', 'Phường Bình Trưng Đông', 'Phường Bình Trưng Tây', 'Phường Cát Lái', 'Phường Thạnh Mỹ Lợi', 'Phường Hiệp Phú', 'Phường Tăng Nhơn Phú A', 'Phường Tăng Nhơn Phú B', 'Phường Phước Long A', 'Phường Phước Long B', 'Phường Trường Thọ', 'Phường Linh Chiểu', 'Phường Linh Tây', 'Phường Linh Trung', 'Phường Linh Xuân', 'Phường Linh Đông', 'Phường Tam Phú', 'Phường Tam Bình', 'Phường Hiệp Bình Chánh', 'Phường Hiệp Bình Phước'] },
                    { name: 'Bình Chánh', wards: ['Thị trấn Tân Túc', 'Xã An Phú Tây', 'Xã Bình Chánh', 'Xã Bình Hưng', 'Xã Bình Lợi', 'Xã Đa Phước', 'Xã Hưng Long', 'Xã Lê Minh Xuân', 'Xã Phạm Văn Hai', 'Xã Phong Phú', 'Xã Quy Đức', 'Xã Tân Kiên', 'Xã Tân Nhựt', 'Xã Tân Quý Tây', 'Xã Vĩnh Lộc A', 'Xã Vĩnh Lộc B'] },
                    { name: 'Hóc Môn', wards: ['Thị trấn Hóc Môn', 'Xã Bà Điểm', 'Xã Đông Thạnh', 'Xã Nhị Bình', 'Xã Tân Hiệp', 'Xã Tân Thới Nhì', 'Xã Tân Xuân', 'Xã Thới Tam Thôn', 'Xã Trung Chánh', 'Xã Xuân Thới Đông', 'Xã Xuân Thới Sơn', 'Xã Xuân Thới Thượng'] },
                    { name: 'Củ Chi', wards: ['Thị trấn Củ Chi', 'Xã An Nhơn Tây', 'Xã An Phú', 'Xã Bình Mỹ', 'Xã Hòa Phú', 'Xã Nhuận Đức', 'Xã Phạm Văn Cội', 'Xã Phú Hòa Đông', 'Xã Phú Mỹ Hưng', 'Xã Tân An Hội', 'Xã Tân Thông Hội', 'Xã Thái Mỹ', 'Xã Trung An', 'Xã Trung Lập Hạ', 'Xã Trung Lập Thượng'] },
                    { name: 'Nhà Bè', wards: ['Thị trấn Nhà Bè', 'Xã Hiệp Phước', 'Xã Long Thới', 'Xã Nhơn Đức', 'Xã Phú Xuân', 'Xã Phước Kiển', 'Xã Phước Lộc'] },
                    { name: 'Cần Giờ', wards: ['Thị trấn Cần Thạnh', 'Xã An Thới Đông', 'Xã Bình Khánh', 'Xã Cần Giờ', 'Xã Long Hòa', 'Xã Lý Nhơn', 'Xã Tam Thôn Hiệp', 'Xã Thạnh An'] }
                ]
            }
        ],
        paymentMethod: 'vietqr', // 'vietqr' | 'atm' | 'visa' | 'ewallet' | 'cod'
        completedOrderNumber: '#157817',
        completedOrderDate: '27/10/2026',

        // Kho Voucher State
        voucherWalletModalOpen: false,
        voucherWalletTab: 'order', // 'shipping' | 'order'
        voucherSearchInput: '',
        appliedVouchers: {
            shipping: null, // voucher object
            order: null     // voucher object
        },
        availableVouchers: [
            {
                id: 'VOUCHER-SHIP-1',
                code: 'FREESHIP35K',
                type: 'shipping',
                title: 'Freeship Toàn Quốc 35.000đ',
                discountAmount: 35000,
                discountType: 'fixed',
                minOrder: 300000,
                description: 'Giảm 35.000đ phí giao hàng tận nơi cho đơn hàng có sản phẩm vật lý từ 300k',
                expiry: '31/12/2026',
                badge: 'Freeship'
            },
            {
                id: 'VOUCHER-SHIP-2',
                code: 'PETSHIP20K',
                type: 'shipping',
                title: 'Hỗ trợ Phí Ship 20.000đ',
                discountAmount: 20000,
                discountType: 'fixed',
                minOrder: 150000,
                description: 'Giảm 20.000đ phí giao hàng cho đơn sản phẩm vật lý từ 150k',
                expiry: '15/12/2026',
                badge: 'Hot'
            },
            {
                id: 'VOUCHER-ORD-1',
                code: 'PETCARE50K',
                type: 'order',
                title: 'Giảm 50.000đ Đơn Hàng',
                discountAmount: 50000,
                discountType: 'fixed',
                minOrder: 350000,
                description: 'Giảm 50.000đ trực tiếp cho đơn hàng sản phẩm hoặc dịch vụ từ 350k',
                expiry: '30/11/2026',
                badge: 'Bán chạy'
            },
            {
                id: 'VOUCHER-ORD-2',
                code: 'PETCARE10',
                type: 'order',
                title: 'Giảm 10% Tối Đa 50.000đ',
                discountPercent: 10,
                maxDiscount: 50000,
                discountType: 'percent',
                minOrder: 250000,
                description: 'Giảm 10% tối đa 50k - Áp dụng cho mọi giỏ hàng từ 250k',
                expiry: '31/12/2026',
                badge: 'Đặc quyền'
            },
            {
                id: 'VOUCHER-ORD-3',
                code: 'VIPCARE100K',
                type: 'order',
                title: 'Ưu Đãi VIP Khách Quen 100.000đ',
                discountAmount: 100000,
                discountType: 'fixed',
                minOrder: 800000,
                description: 'Giảm ngay 100.000đ cho đơn hàng và dịch vụ từ 800.000đ',
                expiry: '31/12/2026',
                badge: 'VIP'
            },
            {
                id: 'VOUCHER-ORD-4',
                code: 'HOTELPROMO',
                type: 'order',
                title: 'Giảm 15% Dịch Vụ Pet Hotel 5 Sao',
                discountPercent: 15,
                maxDiscount: 150000,
                discountType: 'percent',
                minOrder: 400000,
                description: 'Giảm 15% tối đa 150k cho lịch hẹn lưu trú Pet Hotel 5 Sao',
                expiry: '31/12/2026',
                badge: 'Pet Hotel',
                requiresHotel: true
            }
        ],

        // Inventory Hold & Payment Sync State
        currentPendingOrder: null,
        orderCountdownSeconds: 900,
        orderCountdownTimer: null,
        orderStockHeld: false,
        uploadedReceiptUrl: null,
        webhookSuccessReceived: false,
        
        // ==================== 8. TÀI KHOẢN SAAS DASHBOARD ====================
        accountActiveTab: 'info',
        accountSubTab: 'info', // 'info' | 'pets' | 'addresses' | 'orders'
        homeFaqActiveIndex: 0,

        // Modal Hồ Sơ Thú Cưng State
        showPetModal: false,
        editingPet: null,
        petForm: {
            id: null,
            name: '',
            species: 'Chó',
            breed: '',
            gender: 'Đực',
            neutered: false,
            weight: '',
            notes: '',
            avatar: 'https://images.unsplash.com/photo-1543466835-00a7907e9de1?auto=format&fit=crop&w=150&q=80'
        },
        petFormErrors: { name: '', weight: '' },

        // Modal Sổ Địa Chỉ State (AddressSelector TP.HCM)
        editingAddress: null,
        addressForm: {
            id: null,
            name: 'Nguyễn Phương Thảo',
            phone: '0988 123 456',
            street: 'Căn hộ 12.04 Tòa Park 6, Vinhomes Central Park',
            city: 'TP. Hồ Chí Minh',
            district: 'Bình Thạnh',
            ward: 'Phường 22',
            isDefault: true
        },
        addressFormErrors: { name: '', phone: '', street: '' },

        // Modal PetCam360 State (Hotel Camera Live Stream - Mock Simulation Flow)
        showPetCamModal: false,
        isPetCamModalOpen: false,
        isConnecting: false,
        isStreaming: false,
        petCamRoomInput: 'HT-VIP-01',
        petCamConnected: true,
        petCamError: '',
        petCamAngle: 0,
        petCamMicActive: false,

        // Services 3-Step Wizard & Price Matrix Modal
        bookingWizardStep: 1, // 1 | 2 | 3
        showPriceMatrixModal: false,
        hotelServiceType: 'overnight', // 'overnight' | 'daycare'
        
        // Account Tab State (Yêu cầu 3: Tạo state activeTab mặc định là 'profile')
        activeTab: 'profile', // 'profile' | 'pets' | 'address'
        get accountSubTab() { return this.activeTab; },
        set accountSubTab(val) { this.activeTab = val; },
        showChangePasswordModal: false,
        changePasswordForm: { current: '', newPass: '', confirm: '' },
        showAddressModal: false,
        
        // Error Boundary State
        hasRenderError: false,
        renderErrorMessage: '',
        resetRenderError() {
            this.hasRenderError = false;
            this.renderErrorMessage = '';
        },

        filterCategory: 'all', // 'all' | 'Thức ăn & Dinh dưỡng' | 'Phụ kiện & Vệ sinh' | 'Thuốc & Y tế'
        filterServiceCategory: 'all', // 'all' | 'Y Tế & Chăm Sóc Sức Khỏe' | 'Cấp Cứu & Điều Trị Chuyên Sâu' | 'Spa & Làm Đẹp' | 'Lưu Trú & Tiện Ích'
        serviceSearchQuery: '',
        filterArticleCat: 'all',
        searchArticleQuery: '',
        productSearchQuery: '',
        productCategoryFilter: 'all',
        appointmentSearchQuery: '',
        appointmentServiceFilter: 'all',
        orderSearchQuery: '',
        orderStatusFilter: 'all',
        petSearchQuery: '',
        customerSearchQuery: '',

        // Modals flags
        showLoginModal: false,
        loginModalOpen: false,
        showBookingDetailModal: false,
        bookingDetailModalOpen: false,
        showAddPetModal: false,
        addPetModalOpen: false,
        showEditProfileModal: false,
        editProfileModalOpen: false,
        showAddProductModal: false,
        addProductModalOpen: false,
        showRestockModal: false,
        restockModalOpen: false,
        showChatModal: false,
        chatModalOpen: false,
        showCartDrawer: false,
        cartOpen: false,
        showCheckoutModal: false,
        showLoyaltyDetailModal: false,
        loyaltyDetailModalOpen: false,
        showLegalModal: false,
        policyModalOpen: false,
        addAddressModalOpen: false,
        orderDrawerOpen: false,

        selectedServiceModal: null,
        selectedProductModal: null,
        
        // Khối Bác Sĩ Thú Y Tư Vấn (PetShare360)
        selectedArticle: null,
        vetConsultArticles: [
            {
                id: 'vet-art-1',
                title: 'Lịch tiêm phòng dại & 7 bệnh chuẩn nhất cho cún con 2026',
                doctorName: 'BS. Nguyễn Thanh Tùng',
                author: 'BS. Nguyễn Thanh Tùng',
                doctorAvatar: 'https://images.unsplash.com/photo-1622253692010-333f2da6031d?auto=format&fit=crop&w=150&q=80',
                coverImage: 'https://images.unsplash.com/photo-1576201836106-db1758fd1c97?auto=format&fit=crop&w=800&q=80',
                image: 'https://images.unsplash.com/photo-1576201836106-db1758fd1c97?auto=format&fit=crop&w=800&q=80',
                publishDate: '26/10/2026',
                date: '26/10/2026',
                category: 'Y Khoa Dự Phòng',
                views: 3120,
                summary: 'Phác đồ tiêm chủng ngừa Dại và vắc-xin tổng hợp 7 bệnh theo khuyến cáo mới nhất từ Hiệp hội Thú y Thế giới (WSAVA), bảo vệ cún cưng toàn diện trước Parvovirus và Care.',
                fullContent: `
                    <p class="lead font-medium text-slate-700">Tiêm phòng đúng độ tuổi và đủ mũi là biện pháp duy nhất giúp cún con hình thành kháng thể chủ động, tránh nguy cơ tử vong lên đến 90% khi mắc bệnh truyền nhiễm nguy hiểm.</p>
                    <h4 class="font-extrabold text-slate-900 text-sm mt-4 mb-2 flex items-center gap-2"><i class="fa-solid fa-syringe text-teal-600"></i> Phác Đồ 3 Mũi Vắc-Xin Cơ Bản Cho Cún Con</h4>
                    <ul class="list-disc list-inside space-y-1.5 text-slate-600">
                        <li><strong>Mũi 1 (6 - 8 tuần tuổi):</strong> Vắc-xin phòng 5 bệnh cơ bản (Care, Parvo, Viêm gan truyền nhiễm, Ho cũi chó, Cúm).</li>
                        <li><strong>Mũi 2 (10 - 12 tuần tuổi):</strong> Vắc-xin phòng 7 bệnh (Bổ sung thêm 2 chủng xoắn khuẩn Leptospira lây sang người).</li>
                        <li><strong>Mũi 3 (14 - 16 tuần tuổi):</strong> Vắc-xin 7 bệnh nhắc lại kết hợp Vắc-xin phòng bệnh Dại (Rabies bắt buộc theo quy định thú y).</li>
                        <li><strong>Nhắc lại hàng năm:</strong> 01 mũi 7 bệnh và 01 mũi Dại định kỳ mỗi 12 tháng một lần suốt đời bé.</li>
                    </ul>
                    <div class="my-4 p-4 rounded-2xl bg-teal-50 border border-teal-200">
                        <h5 class="font-bold text-teal-900 text-xs mb-1 flex items-center gap-1.5"><i class="fa-solid fa-circle-exclamation text-teal-600"></i> Lưu ý đặc biệt từ Bác sĩ Tùng:</h5>
                        <p class="text-teal-800 text-xs leading-relaxed">Tuyệt đối không tắm cho cún trong vòng 7 ngày sau khi tiêm. Tránh cho bé tiếp xúc với chó lạ hoặc đi dạo nơi công cộng khi chưa hoàn thành đủ 3 mũi vắc-xin cơ sở.</p>
                    </div>
                `
            },
            {
                id: 'vet-art-2',
                title: 'Cách sơ cứu hạ thân nhiệt cho thú cưng vào mùa nóng',
                doctorName: 'BS. Vũ Mai Anh',
                author: 'BS. Vũ Mai Anh',
                doctorAvatar: 'https://images.unsplash.com/photo-1594824813583-9b2f6efd559a?auto=format&fit=crop&w=150&q=80',
                coverImage: 'https://images.unsplash.com/photo-1548767797-d8c844163c4c?auto=format&fit=crop&w=800&q=80',
                image: 'https://images.unsplash.com/photo-1548767797-d8c844163c4c?auto=format&fit=crop&w=800&q=80',
                publishDate: '24/10/2026',
                date: '24/10/2026',
                category: 'Cấp Cứu Thường Thức',
                views: 2840,
                summary: 'Sốc nhiệt (Heatstroke) diễn ra rất nhanh ở vùng khí hậu nhiệt đới như TP.HCM. Nắm rõ các bước sơ cứu tức thì sẽ cứu sống bé cưng trong gang tấc.',
                fullContent: `
                    <p class="lead font-medium text-slate-700">Chó mèo không có tuyến mồ hôi dưới da như người mà chỉ thoát nhiệt qua hơi thở và đệm bàn chân. Khi nhiệt độ môi trường vượt quá 35°C, bé rất dễ rơi vào tình trạng suy hô hấp và trụy tim mạch.</p>
                    <h4 class="font-extrabold text-slate-900 text-sm mt-4 mb-2 flex items-center gap-2"><i class="fa-solid fa-triangle-exclamation text-amber-500"></i> Dấu Hiệu Nhận Biết Thú Cưng Bị Sốc Nhiệt</h4>
                    <ul class="list-disc list-inside space-y-1.5 text-slate-600">
                        <li>Thở dốc dữ dội, lưỡi thè dài và chuyển sang màu tím tái hoặc đỏ sẫm.</li>
                        <li>Chảy nhiều dãi nhớt, mắt đờ đẫn, đứng không vững, run rẩy co giật.</li>
                        <li>Thân nhiệt hậu môn tăng cao vượt mức 40°C.</li>
                    </ul>
                    <h4 class="font-extrabold text-slate-900 text-sm mt-4 mb-2 flex items-center gap-2"><i class="fa-solid fa-kit-medical text-rose-500"></i> 4 Bước Sơ Cứu Khẩn Cấp Tại Chỗ</h4>
                    <ol class="list-decimal list-inside space-y-1.5 text-slate-600">
                        <li><strong>Di chuyển ngay:</strong> Đưa thú cưng vào bóng râm mát, phòng điều hòa hoặc trước quạt gió.</li>
                        <li><strong>Làm mát từ từ:</strong> Dùng khăn thấm nước mát (nhiệt độ phòng) đắp lên đệm bàn chân, bụng, bẹn và nách. Tuyệt đối KHÔNG dội nước đá lạnh vì sẽ gây co mạch ngoại vi và sốc nhiệt ngược.</li>
                        <li><strong>Cấp ẩm:</strong> Thấm một ít nước mát vào môi lưỡi, KHÔNG ép bé uống nước ừng ực nếu bé đang khó thở.</li>
                        <li><strong>Chuyển viện khẩn cấp:</strong> Liên hệ ngay Hotline Cấp cứu PetCare360 24/7 (1900 6868) để được bác sĩ đón và cấp cứu kịp thời.</li>
                    </ol>
                `
            }
        ],

        // Customer Reviews & Lightbox State (PDP)
        showCustomerReviewFormModal: false,
        newReviewRating: 5,
        hoverReviewRating: 0,
        newReviewText: '',
        newReviewMediaList: [],
        showReviewLightboxModal: false,
        reviewLightboxImages: [],
        reviewLightboxIndex: 0,
        onlyWithPhotos: false,

        // Thông tin người đại diện đặt lịch & Địa chỉ PetShip (Checkout Step 2)
        checkoutBookingContactName: 'Nguyễn Phương Thảo',
        checkoutBookingContactPhone: '0988 123 456',
        checkoutBookingContactTouched: {
            name: false,
            phone: false,
            street: false,
            district: false,
            ward: false
        },
        // PetShip Address State (Yêu cầu bắt buộc)
        petShipAddress: {
            street: '',
            city: 'TP. Hồ Chí Minh',
            district: 'Quận 1',
            ward: 'Phường Đa Kao'
        },
        syncWithShippingAddress: false,
        petShipAddressTouched: {
            street: false,
            district: false,
            ward: false
        },
        checkoutPetShipMode: null, // null (tự động theo giỏ) | 'petship' | 'facility'

        get checkoutPetShipAddress() {
            return this.petShipAddress;
        },
        set checkoutPetShipAddress(v) {
            this.petShipAddress = v;
        },
        selectedPaymentMethod: 'vietqr',

        selectedArticleModal: null,
        selectedPetHealthModal: null,
        selectedOrder: null,

        // Login form
        loginUsername: '',
        loginPassword: '',
        loginError: '',

        // Lỗi form thêm thú cưng
        petFormError: '',

        // Hồ sơ người dùng
        customerProfile: {
            id: 1,
            name: 'Nguyễn Phương Thảo',
            phone: '0988 123 456',
            email: 'phuongthao.petcare@gmail.com',
            address: 'Căn hộ 12.04 Tòa Park 6, Vinhomes Central Park, Bình Thạnh, TP.HCM',
            avatar: 'https://images.unsplash.com/photo-1534528741775-53994a69daeb?auto=format&fit=crop&w=300&q=80',
            points: 3450,
            tier: 'Thành viên Vàng',
            nextTierPoints: 7000,
            petCount: 3,
            activeBookings: 2,
            totalSpent: 18500000
        },
        get userProfile() { return this.customerProfile; },
        set userProfile(val) { this.customerProfile = val; },

        // Danh sách địa chỉ nhận hàng (Mock data: 1 ở Quận 1 gắn tag Mặc định, 1 ở Quận 7)
        addresses: [
            { 
                id: 1, 
                tag: 'Cơ sở / Văn phòng', 
                name: 'Nguyễn Phương Thảo',
                receiver: 'Nguyễn Phương Thảo',
                recipient: 'Nguyễn Phương Thảo',
                phone: '0988 123 456',
                street: 'Tầng 18 Tòa nhà Bitexco, Số 2 Hải Triều',
                district: 'Quận 1',
                ward: 'Phường Bến Nghé',
                city: 'TP. Hồ Chí Minh',
                fullAddress: 'Tầng 18 Tòa nhà Bitexco, Số 2 Hải Triều, Phường Bến Nghé, Quận 1, TP. Hồ Chí Minh', 
                isDefault: true 
            },
            { 
                id: 2, 
                tag: 'Biệt thự riêng', 
                name: 'Nguyễn Phương Thảo',
                receiver: 'Nguyễn Phương Thảo',
                recipient: 'Nguyễn Phương Thảo',
                phone: '0988 123 456',
                street: 'Biệt thự Chateau, Số 12 Đường 19, Phú Mỹ Hưng',
                district: 'Quận 7',
                ward: 'Phường Tân Phú',
                city: 'TP. Hồ Chí Minh',
                fullAddress: 'Biệt thự Chateau, Số 12 Đường 19, Phú Mỹ Hưng, Phường Tân Phú, Quận 7, TP. Hồ Chí Minh', 
                isDefault: false 
            }
        ],
        get savedAddresses() { return this.addresses; },
        set savedAddresses(val) { this.addresses = val; },

        // Đơn hàng của khách hàng
        customerOrders: [
            {
                id: 'ORD-8821',
                date: '2026-10-20',
                items: 'Royal Canin Mini Adult (1kg), Sữa tắm Davis 4%',
                total: 700000,
                status: 'Đã thanh toán',
                paymentMethod: 'Chuyển khoản VietQR'
            },
            {
                id: 'ORD-8710',
                date: '2026-09-15',
                items: 'Gói Spa & Grooming Cắt Tỉa Lông Toàn Diện (Bé Bơ)',
                total: 350000,
                status: 'Hoàn thành',
                paymentMethod: 'Ví MoMo'
            }
        ],

        // 3 Thú cưng chi tiết đầy đủ 4 nhóm thông tin
        pets: [
            {
                id: 1,
                name: 'Bơ (Butter)',
                type: 'Chó',
                species: 'Chó',
                breed: 'Corgi Pembroke Welsh',
                gender: 'Đực',
                age: '2 tuổi (15/04/2024)',
                weight: '11.5',
                chipId: '900118000452311',
                chip: '900118000452311',
                avatar: 'https://images.unsplash.com/photo-1543466835-00a7907e9de1?auto=format&fit=crop&w=400&q=80',
                image: 'https://images.unsplash.com/photo-1543466835-00a7907e9de1?auto=format&fit=crop&w=400&q=80',
                appearance: 'Lông vàng trắng ngắn mượt, tai to dựng đứng, đuôi cộc tròn, ngực trắng yếm đôi',
                health: 'Khỏe mạnh, vừa hoàn thành điều trị viêm kẽ móng chân',
                allergies: 'Không dị ứng thuốc, nhạy cảm với thức ăn chứa nhiều mỡ động vật',
                lastVaccine: 'Vắc-xin 7 bệnh chó Nobivac (15/01/2026)',
                nextVaccine: '15/01/2027 (Nhắc lại hàng năm)',
                diet: 'Hạt Royal Canin Mini Adult (80g/ngày), trộn 1/2 hộp Pate Monge gà tây, ăn 2 bữa/ngày',
                habits: 'Thích đi dạo công viên 17h chiều, thích bắt bóng tennis, rất quấn chủ',
                personality: 'Năng động, thân thiện, sủa cảnh giác người lạ gõ cửa, sợ tiếng máy sấy to',
                ownerName: 'Nguyễn Phương Thảo',
                ownerPhone: '0988 123 456',
                ownerAddress: 'Căn hộ 12.04 Tòa Park 6, Vinhomes Central Park, Bình Thạnh, TP.HCM',
                ownerEmergency: '0912 345 678 (Chồng - Anh Hoàng)',
                isDefault: true,
                vaccines: [
                    { name: 'Vắc-xin 7 bệnh chó (Nobivac DHPPi + L4)', date: '15/01/2026', doctor: 'ThS.BS Nguyễn Minh Quân', nextDate: '15/01/2027', status: 'Đã hoàn thành' },
                    { name: 'Phòng ngừa dại (Rabisin)', date: '15/01/2026', doctor: 'ThS.BS Nguyễn Minh Quân', nextDate: '15/01/2027', status: 'Đã hoàn thành' },
                    { name: 'Xổ giun định kỳ & Nhỏ gáy Advocate', date: '01/03/2026', doctor: 'BS Đỗ Hoàng Nam', nextDate: '01/06/2026', status: 'Sắp tới hạn' }
                ],
                medicalHistory: [
                    { date: '10/02/2026', diagnosis: 'Viêm da kẽ ngón chân do ẩm ướt', treatment: 'Vệ sinh Chlorhexidine 2%, bôi kem kháng viêm 5 ngày', notes: 'Giữ chân khô ráo sau khi đi dạo' },
                    { date: '05/11/2025', diagnosis: 'Khám sức khỏe tổng quát & Siêu âm ổ bụng', treatment: 'Chỉ số gan thận bình thường, thể trạng khỏe mạnh', notes: 'Bổ sung thêm glucosamine hỗ trợ cột sống ngắn' }
                ]
            },
            {
                id: 2,
                name: 'Mochi',
                type: 'Mèo',
                species: 'Mèo',
                breed: 'Anh Lông Ngắn (Silver Shaded)',
                gender: 'Cái',
                age: '1.5 tuổi (20/10/2024)',
                weight: '4.2',
                chipId: '900118000789123',
                chip: '900118000789123',
                avatar: 'https://images.unsplash.com/photo-1514888286974-6c03e2ca1dba?auto=format&fit=crop&w=400&q=80',
                image: 'https://images.unsplash.com/photo-1514888286974-6c03e2ca1dba?auto=format&fit=crop&w=400&q=80',
                appearance: 'Lông ánh bạc silver shaded dày mịn, mắt xanh lục bảo to tròn, mũi hồng',
                health: 'Đã triệt sản nội soi, vết mổ liền đẹp, cân nặng ổn định',
                allergies: 'Dị ứng phấn hoa nhẹ, nhạy cảm với thuốc gây mê nhóm ketamine',
                lastVaccine: 'Vắc-xin 4 bệnh mèo Purevax (20/12/2025)',
                nextVaccine: '20/12/2026',
                diet: 'Hạt Royal Canin Kitten & Sterilised (60g/ngày), thưởng 1 thanh Ciao Churu lúc 20h',
                habits: 'Thích nằm sưởi nắng ban công, cào móng trên trụ đay, ngủ cùng chủ buổi tối',
                personality: 'Điềm đạm, ít kêu, thích được gãi cằm, hay trốn dưới gầm giường khi nhà có khách lạ',
                ownerName: 'Nguyễn Phương Thảo',
                ownerPhone: '0988 123 456',
                ownerAddress: 'Căn hộ 12.04 Tòa Park 6, Vinhomes Central Park, Bình Thạnh, TP.HCM',
                ownerEmergency: '0912 345 678 (Chồng - Anh Hoàng)',
                isDefault: false,
                vaccines: [
                    { name: 'Vắc-xin 4 bệnh mèo (Purevax RCPCh)', date: '20/12/2025', doctor: 'BS Trần Thu Hà', nextDate: '20/12/2026', status: 'Đã hoàn thành' },
                    { name: 'Vắc-xin phòng dại (Rabisin)', date: '20/12/2025', doctor: 'BS Trần Thu Hà', nextDate: '20/12/2026', status: 'Đã hoàn thành' }
                ],
                medicalHistory: [
                    { date: '12/10/2025', diagnosis: 'Phẫu thuật triệt sản nội soi vi phẫu', treatment: 'Hồi phục hoàn toàn sau 48h, chỉ tự tiêu', notes: 'Đã lành sẹo đẹp, chế độ dinh dưỡng hạt Sterilised' }
                ]
            },
            {
                id: 3,
                name: 'Đậu Đậu',
                type: 'Chó',
                species: 'Chó',
                breed: 'Poodle Tiny',
                gender: 'Đực',
                age: '3 tuổi (08/06/2023)',
                weight: '3.6',
                chipId: '900118000994120',
                chip: '900118000994120',
                avatar: 'https://images.unsplash.com/photo-1583511655857-d19b40a7a54e?auto=format&fit=crop&w=400&q=80',
                image: 'https://images.unsplash.com/photo-1583511655857-d19b40a7a54e?auto=format&fit=crop&w=400&q=80',
                appearance: 'Lông nâu đỏ xoăn tít bồng bềnh, dáng nhỏ nhắn, chân ngắn đáng yêu',
                health: 'Răng miệng sạch mảng bám, mắt sáng không bị ố vàng khóe mắt',
                allergies: 'Tiền sử dị ứng đạm thịt bò (ngứa và đỏ tai)',
                lastVaccine: 'Vắc-xin 7 bệnh Nobivac (05/08/2025)',
                nextVaccine: '05/08/2026',
                diet: 'Hạt dinh dưỡng hữu cơ không thịt bò, bổ sung rau củ tươi luộc chín',
                habits: 'Thích được bế ẵm, thích mặc áo len mùa đông, thích đuổi laser',
                personality: 'Thông minh, hoạt bát, hay làm trò xin ăn, thích chơi đùa với trẻ nhỏ',
                ownerName: 'Nguyễn Phương Thảo',
                ownerPhone: '0988 123 456',
                ownerAddress: 'Căn hộ 12.04 Tòa Park 6, Vinhomes Central Park, Bình Thạnh, TP.HCM',
                ownerEmergency: '0912 345 678 (Chồng - Anh Hoàng)',
                isDefault: false,
                vaccines: [
                    { name: 'Vắc-xin 7 bệnh chó (Nobivac DHPPi)', date: '05/08/2025', doctor: 'ThS.BS Nguyễn Minh Quân', nextDate: '05/08/2026', status: 'Đã hoàn thành' },
                    { name: 'Phòng dại Rabisin', date: '05/08/2025', doctor: 'ThS.BS Nguyễn Minh Quân', nextDate: '05/08/2026', status: 'Đã hoàn thành' }
                ],
                medicalHistory: [
                    { date: '14/01/2026', diagnosis: 'Lấy cao răng siêu âm & đánh bóng răng', treatment: 'Vệ sinh vôi răng độ 2, xịt keo ong khử khuẩn', notes: 'Duy trì gặm thanh sạch răng hàng ngày' }
                ]
            }
        ],
        get allPets() { return this.pets; },
        set allPets(val) { this.pets = val; },
        get myPets() { return this.pets; },
        set myPets(val) { this.pets = val; },

        // 12 SẢN PHẨM PHÂN LOẠI CHÍNH XÁC THEO 3 DANH MỤC
        products: [
            // Danh mục 1: Thức ăn & Dinh dưỡng (6 sản phẩm)
            {
                id: 1,
                sku: 'PET-FD01',
                name: 'Thức Ăn Hạt Royal Canin Mini Adult (Chó Nhỏ)',
                variantConfig: {
                    weights: [
                        { label: '1kg', price: 185000, sub: 'Dùng thử' },
                        { label: '3kg', price: 520000, sub: 'Phổ biến nhất', tag: 'Hot' },
                        { label: '10kg', price: 1650000, sub: 'Tiết kiệm' }
                    ],
                    flavors: [
                        { label: 'Vị Cá Hồi (Dưỡng lông & Da)', id: 'salmon' },
                        { label: 'Vị Thịt Bò (Phát triển cơ bắp)', id: 'beef' }
                    ]
                },
                variants: [
                    { label: '1kg', price: 185000 },
                    { label: '3kg', price: 520000 },
                    { label: '10kg', price: 1650000 }
                ],
                brand: 'Royal Canin (Pháp)',
                price: 360000,
                rating: 4.9,
                reviews: 184,
                reviewsCount: 184,
                sold: 1420,
                stockQ1: 35,
                stockBT: 28,
                stockQ7: 42,
                q1: 35, bt: 28, q7: 42,
                category: 'Thức ăn & Dinh dưỡng',
                categoryAdmin: 'Thức ăn & Dinh dưỡng',
                img: 'https://images.unsplash.com/photo-1589924691995-400dc9ecc119?auto=format&fit=crop&w=500&q=80', image: 'https://images.unsplash.com/photo-1589924691995-400dc9ecc119?auto=format&fit=crop&w=500&q=80',
                image: 'https://images.unsplash.com/photo-1589924691995-400dc9ecc119?auto=format&fit=crop&w=500&q=80',
                desc: 'Hạt dinh dưỡng cao cấp dành cho chó trưởng thành giống nhỏ từ 10 tháng đến 8 tuổi. Giúp duy trì cân nặng lý tưởng nhờ hàm lượng L-carnitine tối ưu và hỗ trợ sức khỏe răng miệng tối đa.',
                description: 'Hạt dinh dưỡng cao cấp dành cho chó trưởng thành giống nhỏ từ 10 tháng đến 8 tuổi.',
                ingredients: 'Protein gia cầm tách nước, bắp, bột bắp, chất béo động vật, gluten bắp, protein thực vật cô lập, lúa mì, khoáng chất, củ cải đường, dầu cá, men bia.',
                usage: 'Cho ăn theo trọng lượng: Chó 2-4kg: 40-70g/ngày; Chó 5-8kg: 80-120g/ngày.'
            },
            {
                id: 2,
                sku: 'PET-FD02',
                name: 'Hạt Royal Canin Kitten Dinh Dưỡng Toàn Diện Cho Mèo Con',
                variantConfig: {
                    weights: [
                        { label: '1kg', price: 195000, sub: 'Gói nhỏ' },
                        { label: '2kg', price: 380000, sub: 'Phổ biến nhất', tag: 'Best Seller' },
                        { label: '10kg', price: 1750000, sub: 'Bao lớn' }
                    ],
                    flavors: [
                        { label: 'Vị Cá Ngừ & Gà', id: 'tuna' },
                        { label: 'Vị Cá Hồi & Sữa', id: 'salmon' }
                    ]
                },
                variants: [
                    { label: '1kg', price: 195000 },
                    { label: '2kg', price: 380000 },
                    { label: '10kg', price: 1750000 }
                ],
                species: 'Mèo',
                productType: 'Thức ăn hạt',
                brandName: 'Royal Canin',
                originalPrice: 480000,
                discountPercent: '-18%',
                expressShip: true,
                brand: 'Royal Canin (Pháp)',
                price: 395000,
                rating: 5.0,
                reviews: 216,
                reviewsCount: 216,
                sold: 1890,
                stockQ1: 45,
                stockBT: 30,
                stockQ7: 50,
                q1: 45, bt: 30, q7: 50,
                category: 'Thức ăn & Dinh dưỡng',
                categoryAdmin: 'Thức ăn & Dinh dưỡng',
                img: 'https://images.unsplash.com/photo-1548767797-d8c844163c4c?auto=format&fit=crop&w=500&q=80', image: 'https://images.unsplash.com/photo-1548767797-d8c844163c4c?auto=format&fit=crop&w=500&q=80',
                image: 'https://images.unsplash.com/photo-1548767797-d8c844163c4c?auto=format&fit=crop&w=500&q=80',
                desc: 'Công thức đặc chế cho mèo con từ 4 đến 12 tháng tuổi. Bổ sung hệ dưỡng chất tăng cường hệ miễn dịch tự nhiên, DHA phát triển não bộ và protein dễ tiêu hóa LIP.',
                description: 'Công thức đặc chế cho mèo con từ 4 đến 12 tháng tuổi.',
                ingredients: 'Protein gia cầm sấy khô, gạo, gluten lúa mì, mỡ động vật, bột ngô, men thủy phân, dầu đậu nành.',
                usage: 'Mèo con 4-6 tháng: 55-70g/ngày; Mèo con 7-12 tháng: 60-80g/ngày.'
            },
            {
                id: 3,
                sku: 'PET-FD03',
                name: 'Thức Ăn Hạt Orijen Original Biologically Appropriate',
                variantConfig: {
                    weights: [
                        { label: '1kg', price: 295000, sub: 'Gói dùng thử' },
                        { label: '2kg', price: 560000, sub: 'Phổ biến nhất', tag: 'Khuyên Dùng' },
                        { label: '6kg', price: 1550000, sub: 'Tiết kiệm' }
                    ]
                },
                variants: [
                    { label: '1kg', price: 295000 },
                    { label: '2kg', price: 560000 },
                    { label: '6kg', price: 1550000 }
                ],
                brand: 'Orijen (Canada)',
                price: 890000,
                rating: 4.9,
                reviews: 92,
                reviewsCount: 92,
                sold: 530,
                stockQ1: 18,
                stockBT: 12,
                stockQ7: 15,
                q1: 18, bt: 12, q7: 15,
                category: 'Thức ăn & Dinh dưỡng',
                categoryAdmin: 'Thức ăn & Dinh dưỡng',
                img: 'https://images.unsplash.com/photo-1568640347023-a616a30bc3bd?auto=format&fit=crop&w=500&q=80', image: 'https://images.unsplash.com/photo-1568640347023-a616a30bc3bd?auto=format&fit=crop&w=500&q=80',
                image: 'https://images.unsplash.com/photo-1568640347023-a616a30bc3bd?auto=format&fit=crop&w=500&q=80',
                desc: 'Dòng thức ăn sinh học chuẩn tự nhiên cao cấp bậc nhất thế giới, chứa 85% thành phần từ gia cầm thả vườn, cá hoang dã và trứng tươi nguyên quả. Không ngũ cốc.',
                description: 'Dòng thức ăn sinh học chuẩn tự nhiên cao cấp bậc nhất thế giới.',
                ingredients: 'Thịt gà tươi 13%, thịt gà tây tươi 7%, trứng nguyên quả tươi 7%, gan gà tươi 6%, cá trích tươi 6%.',
                usage: 'Thức ăn dinh dưỡng đậm đặc, nên chuyển đổi thức ăn từ từ trong vòng 7 ngày.'
            },
            {
                id: 4,
                sku: 'PET-PT01',
                name: 'Combo 12 Lon Pate Monge Hạt Bổ Dưỡng Cho Chó (Ý)',
                variantConfig: null,
                variants: [],
                species: 'Chó',
                productType: 'Pate',
                brandName: 'Monge',
                originalPrice: 520000,
                discountPercent: '-20%',
                expressShip: true,
                brand: 'Monge (Italy)',
                price: 420000,
                rating: 4.8,
                reviews: 135,
                reviewsCount: 135,
                sold: 1120,
                stockQ1: 30,
                stockBT: 25,
                stockQ7: 35,
                q1: 30, bt: 25, q7: 35,
                category: 'Thức ăn & Dinh dưỡng',
                categoryAdmin: 'Thức ăn & Dinh dưỡng',
                img: 'https://images.unsplash.com/photo-1601758228041-f3b2795255f1?auto=format&fit=crop&w=500&q=80', image: 'https://images.unsplash.com/photo-1601758228041-f3b2795255f1?auto=format&fit=crop&w=500&q=80',
                image: 'https://images.unsplash.com/photo-1601758228041-f3b2795255f1?auto=format&fit=crop&w=500&q=80',
                desc: 'Pate thịt tươi nấu chậm từ nước Ý với các vị gà tây, cá hồi, thịt bò kết hợp rau củ tươi. Không phẩm màu, không chất bảo quản hóa học.',
                description: 'Pate thịt tươi nấu chậm từ nước Ý.',
                ingredients: 'Thịt tươi nguyên miếng 80%, khoáng chất, vitamin A, D3, E tự nhiên, thảo mộc địa trung hải.',
                usage: 'Dùng ăn trực tiếp hoặc trộn cùng hạt khô để kích thích vị giác.'
            },
            {
                id: 5,
                sku: 'PET-PT02',
                name: 'Pate Ciao Churu Cá Ngừ & Sò Điệp Bổ Sung Nước Cho Mèo (Gói 20 Thanh)',
                variantConfig: null,
                variants: [],
                species: 'Mèo',
                productType: 'Pate',
                brandName: 'Ciao Churu',
                originalPrice: 280000,
                discountPercent: '-23%',
                expressShip: true,
                brand: 'Inaba Ciao (Nhật Bản)',
                price: 215000,
                rating: 5.0,
                reviews: 410,
                reviewsCount: 410,
                sold: 3400,
                stockQ1: 85,
                stockBT: 65,
                stockQ7: 95,
                q1: 85, bt: 65, q7: 95,
                category: 'Thức ăn & Dinh dưỡng',
                categoryAdmin: 'Thức ăn & Dinh dưỡng',
                img: 'https://images.unsplash.com/photo-1533738363-b7f9aef128ce?auto=format&fit=crop&w=500&q=80', image: 'https://images.unsplash.com/photo-1533738363-b7f9aef128ce?auto=format&fit=crop&w=500&q=80',
                image: 'https://images.unsplash.com/photo-1533738363-b7f9aef128ce?auto=format&fit=crop&w=500&q=80',
                desc: 'Treat dạng kem số 1 tại Nhật Bản, vị thơm ngon cuốn hút mọi chú mèo. Cung cấp nước dồi dào ngừa sỏi thận và chiết xuất trà xanh giảm mùi hôi chất thải.',
                description: 'Treat dạng kem số 1 tại Nhật Bản, vị thơm ngon cuốn hút.',
                ingredients: 'Thịt cá ngừ tươi Maguro, chiết xuất sò điệp, collagen biển, chiết xuất trà xanh.',
                usage: 'Cho ăn như món tráng miệng hoặc phần thưởng khi huấn luyện, 2-4 thanh mỗi ngày.'
            },
            {
                id: 6,
                sku: 'PET-MD03',
                name: 'Gel Dinh Dưỡng Bổ Sung Năng Lượng & Vitamin Nutri-plus Gel',
                variantConfig: null,
                variants: [],
                species: 'Chó',
                productType: 'Thuốc thú y',
                brandName: 'Virbac',
                originalPrice: 350000,
                discountPercent: '-15%',
                expressShip: true,
                brand: 'Virbac (Pháp)',
                price: 295000,
                rating: 5.0,
                reviews: 260,
                reviewsCount: 260,
                sold: 2150,
                stockQ1: 2,
                stockBT: 2,
                stockQ7: 2,
                q1: 2, bt: 2, q7: 2, // Tổng tồn kho = 6 (Dưới 10 để demo cảnh báo sắp hết hàng)
                category: 'Thức ăn & Dinh dưỡng',
                categoryAdmin: 'Thức ăn & Dinh dưỡng',
                img: 'https://images.unsplash.com/photo-1548767797-d8c844163c4c?auto=format&fit=crop&w=500&q=80', image: 'https://images.unsplash.com/photo-1548767797-d8c844163c4c?auto=format&fit=crop&w=500&q=80',
                image: 'https://images.unsplash.com/photo-1548767797-d8c844163c4c?auto=format&fit=crop&w=500&q=80',
                desc: 'Thực phẩm bổ sung năng lượng cao cấp chứa đầy đủ vitamin nhóm B, A, D, E và các khoáng chất thiết yếu cho thú cưng đang dưỡng bệnh, sau phẫu thuật hoặc mẹ mang thai/cho con bú.',
                description: 'Thực phẩm bổ sung năng lượng cao cấp chứa đầy đủ vitamin.',
                ingredients: 'Vitamin A, D3, E, B1, B2, B6, B12, Nicotinamide, Canxi Pantothenate, Axit Folic, Sắt, Mangan, Magiê.',
                usage: 'Cho ăn trực tiếp hoặc trộn vào thức ăn. Liều lượng: 1-2 muỗng cà phê/5kg thể trọng.'
            },

            // Danh mục 2: Phụ kiện & Vệ sinh (4 sản phẩm)
            {
                id: 7,
                sku: 'PET-VS01',
                name: 'Cát Đậu Nành Tofu Cature Kháng Khuẩn Tự Nhiên (Hương Trà Xanh 6L)',
                variantConfig: null,
                variants: [
                    { label: '1kg', price: 165000 },
                    { label: '3kg', price: 462000 },
                    { label: '10kg', price: 1465000 }
                ],
                species: 'Mèo',
                productType: 'Cát vệ sinh',
                brandName: 'Cature',
                originalPrice: 220000,
                discountPercent: '-25%',
                expressShip: true,
                brand: 'Cature (Mỹ)',
                price: 165000,
                rating: 4.8,
                reviews: 280,
                reviewsCount: 280,
                sold: 2890,
                stockQ1: 60,
                stockBT: 45,
                stockQ7: 75,
                q1: 60, bt: 45, q7: 75,
                category: 'Phụ kiện & Vệ sinh',
                categoryAdmin: 'Phụ kiện & Vệ sinh',
                img: 'https://images.unsplash.com/photo-1541781774459-bb2af2f05b55?auto=format&fit=crop&w=500&q=80', image: 'https://images.unsplash.com/photo-1541781774459-bb2af2f05b55?auto=format&fit=crop&w=500&q=80',
                image: 'https://images.unsplash.com/photo-1541781774459-bb2af2f05b55?auto=format&fit=crop&w=500&q=80',
                desc: '100% bã đậu nành tự nhiên vón cục siêu tốc trong 3 giây, kiểm soát mùi hôi vượt trội, tan hoàn toàn trong nước xả bồn cầu cực kỳ tiện lợi và thân thiện môi trường.',
                description: '100% bã đậu nành tự nhiên vón cục siêu tốc trong 3 giây.',
                ingredients: 'Sợi đậu nành hữu cơ, tinh bột ngô tự nhiên, chiết xuất lá trà xanh diệt khuẩn.',
                usage: 'Đổ cát vào khay vệ sinh độ dày khoảng 5-7cm. Dọn các cục vón hàng ngày.'
            },
            {
                id: 8,
                sku: 'PET-VS02',
                name: 'Sữa Tắm Trị Nấm & Khử Mùi Hôi Cho Thú Cưng Davis Chlorhexidine 4%',
                variantConfig: null,
                variants: [],
                species: 'Chó',
                productType: 'Thuốc thú y',
                brandName: 'Davis',
                originalPrice: 420000,
                discountPercent: '-20%',
                expressShip: true,
                brand: 'Davis (Mỹ)',
                price: 340000,
                rating: 4.9,
                reviews: 145,
                reviewsCount: 145,
                sold: 980,
                stockQ1: 22,
                stockBT: 18,
                stockQ7: 25,
                q1: 22, bt: 18, q7: 25,
                category: 'Phụ kiện & Vệ sinh',
                categoryAdmin: 'Phụ kiện & Vệ sinh',
                img: 'https://images.unsplash.com/photo-1535294435445-d7249524ef2e?auto=format&fit=crop&w=500&q=80', image: 'https://images.unsplash.com/photo-1535294435445-d7249524ef2e?auto=format&fit=crop&w=500&q=80',
                image: 'https://images.unsplash.com/photo-1535294435445-d7249524ef2e?auto=format&fit=crop&w=500&q=80',
                desc: 'Sữa tắm dược liệu đặc trị viêm da, nấm da, vi khuẩn và mùi hôi khó chịu trên chó mèo. Chứa hoạt chất Chlorhexidine Gluconate 4% được các bác sĩ da liễu thú y khuyên dùng.',
                description: 'Sữa tắm dược liệu đặc trị viêm da, nấm da, vi khuẩn.',
                ingredients: 'Chlorhexidine Gluconate 4.0%, chất tạo bọt dịu nhẹ từ dừa, tinh dầu dưỡng ẩm da.',
                usage: 'Làm ướt lông, thoa dầu tắm tạo bọt và xoa bóp đều trong 5-10 phút rồi xả sạch với nước.'
            },
            {
                id: 9,
                sku: 'PET-PK01',
                name: 'Balo Phi Thuyền Vận Chuyển Thú Cưng Thông Khí Đa Chiều VIP',
                variantConfig: null,
                variants: [],
                species: 'Mèo',
                productType: 'Phụ kiện & Đồ chơi',
                brandName: 'PetCare Pro',
                originalPrice: 650000,
                discountPercent: '-25%',
                expressShip: true,
                brand: 'PetCare Pro',
                price: 490000,
                rating: 4.7,
                reviews: 86,
                reviewsCount: 86,
                sold: 620,
                stockQ1: 15,
                stockBT: 10,
                stockQ7: 12,
                q1: 15, bt: 10, q7: 12,
                category: 'Phụ kiện & Vệ sinh',
                categoryAdmin: 'Phụ kiện & Vệ sinh',
                img: 'https://images.unsplash.com/photo-1522276498395-f4f68f7f8454?auto=format&fit=crop&w=500&q=80', image: 'https://images.unsplash.com/photo-1522276498395-f4f68f7f8454?auto=format&fit=crop&w=500&q=80',
                image: 'https://images.unsplash.com/photo-1522276498395-f4f68f7f8454?auto=format&fit=crop&w=500&q=80',
                desc: 'Balo vận chuyển thú cưng cao cấp chất liệu nhựa ABS cứng cáp chống va đập, nắp trong suốt tầm nhìn rộng, hệ thống 9 lỗ thoáng khí và đệm lót êm ái cho bé dưới 8kg.',
                description: 'Balo vận chuyển thú cưng cao cấp chất liệu nhựa ABS cứng cáp.',
                ingredients: 'Nhựa ABS an toàn thực phẩm, vải Oxford 900D chống thấm, lưới thép không gỉ.',
                usage: 'Phù hợp khi chở bé đi tiêm phòng, du lịch hoặc dạo phố an toàn tuyệt đối.'
            },
            {
                id: 10,
                sku: 'PET-PK02',
                name: 'Trụ Cào Móng Cây Cat Tree 3 Tầng Kèm Nhà Cầu Ngủ Mèo',
                variantConfig: null,
                variants: [],
                species: 'Mèo',
                productType: 'Phụ kiện & Đồ chơi',
                brandName: 'CozyPet',
                originalPrice: 850000,
                discountPercent: '-20%',
                expressShip: true,
                brand: 'CozyPet',
                price: 680000,
                rating: 4.9,
                reviews: 64,
                reviewsCount: 64,
                sold: 410,
                stockQ1: 10,
                stockBT: 8,
                stockQ7: 14,
                q1: 10, bt: 8, q7: 14,
                category: 'Phụ kiện & Vệ sinh',
                categoryAdmin: 'Phụ kiện & Vệ sinh',
                img: 'https://images.unsplash.com/photo-1545249390-6bdfa286032f?auto=format&fit=crop&w=500&q=80', image: 'https://images.unsplash.com/photo-1545249390-6bdfa286032f?auto=format&fit=crop&w=500&q=80',
                image: 'https://images.unsplash.com/photo-1545249390-6bdfa286032f?auto=format&fit=crop&w=500&q=80',
                desc: 'Cây cào móng cao cấp quấn dây đay sisal tự nhiên bền chắc, khung gỗ ép công nghiệp chịu lực, bọc vải nhung mềm mịn giúp mèo xả stress và bảo vệ sofa nội thất gia đình.',
                description: 'Cây cào móng cao cấp quấn dây đay sisal tự nhiên bền chắc.',
                ingredients: 'Gỗ chịu lực MDF, dây thừng Sisal tự nhiên, vải nỉ lông cừu nhân tạo.',
                usage: 'Đặt tại góc phòng khách nơi mèo thường xuyên qua lại hoặc gần cửa sổ đón nắng.'
            },

            // Danh mục 3: Thuốc & Y tế (2 sản phẩm)
            {
                id: 11,
                sku: 'PET-MD01',
                name: 'Thuốc Trị Ve Rận & Tẩy Giun NexGard Spectra (Dạng Viên Nhai Thịt Bò)',
                variantConfig: null,
                variants: [],
                species: 'Chó',
                productType: 'Thuốc thú y',
                brandName: 'Boehringer Ingelheim',
                originalPrice: 580000,
                discountPercent: '-20%',
                expressShip: true,
                brand: 'Boehringer Ingelheim (Pháp)',
                price: 460000,
                rating: 5.0,
                reviews: 320,
                reviewsCount: 320,
                sold: 2100,
                stockQ1: 30,
                stockBT: 25,
                stockQ7: 35,
                q1: 30, bt: 25, q7: 35,
                category: 'Thuốc & Y tế',
                categoryAdmin: 'Thuốc & Y tế',
                img: 'https://images.unsplash.com/photo-1576201836106-db1758fd1c97?auto=format&fit=crop&w=500&q=80', image: 'https://images.unsplash.com/photo-1576201836106-db1758fd1c97?auto=format&fit=crop&w=500&q=80',
                image: 'https://images.unsplash.com/photo-1576201836106-db1758fd1c97?auto=format&fit=crop&w=500&q=80',
                desc: 'Viên nhai vị thịt bò thơm ngon bảo vệ toàn diện 1 tháng: tiêu diệt bọ chét, ve chó, ghẻ Demodex, phòng giun tim và tẩy sạch các loại giun đường ruột.',
                description: 'Viên nhai vị thịt bò thơm ngon bảo vệ toàn diện 1 tháng.',
                ingredients: 'Afoxolaner và Milbemycin Oxime tinh khiết chuẩn dược phẩm thú y quốc tế.',
                usage: 'Cho chó nhai trực tiếp như bánh thưởng. Dùng định kỳ 1 viên/tháng cho cún từ 8 tuần tuổi.'
            },
            {
                id: 12,
                sku: 'PET-MD02',
                name: 'Tuýp Nhỏ Gáy Phòng Trị Ký Sinh Trùng Toàn Diện Cho Mèo Revolution Plus',
                variantConfig: null,
                variants: [],
                species: 'Mèo',
                productType: 'Thuốc thú y',
                brandName: 'Zoetis',
                originalPrice: 480000,
                discountPercent: '-20%',
                expressShip: true,
                brand: 'Zoetis (Mỹ)',
                price: 385000,
                rating: 4.9,
                reviews: 198,
                reviewsCount: 198,
                sold: 1650,
                stockQ1: 38,
                stockBT: 28,
                stockQ7: 42,
                q1: 38, bt: 28, q7: 42,
                category: 'Thuốc & Y tế',
                categoryAdmin: 'Thuốc & Y tế',
                img: 'https://images.unsplash.com/photo-1583337130417-3346a1be7dee?auto=format&fit=crop&w=500&q=80', image: 'https://images.unsplash.com/photo-1583337130417-3346a1be7dee?auto=format&fit=crop&w=500&q=80',
                image: 'https://images.unsplash.com/photo-1583337130417-3346a1be7dee?auto=format&fit=crop&w=500&q=80',
                desc: 'Dược chất thế hệ mới tiêu diệt 6 loại ký sinh trùng gây hại trên mèo: bọ chét, ấu trùng bọ chét, ve, rận tai, giun tim, giun đũa và giun móc chỉ với 1 giọt nhỏ gáy.',
                description: 'Dược chất thế hệ mới tiêu diệt 6 loại ký sinh trùng trên mèo.',
                ingredients: 'Selamectin và Sarolaner nồng độ cao an toàn cho mèo từ 8 tuần tuổi.',
                usage: 'Vạch lông sau gáy mèo và bóp hết tuýp thuốc trực tiếp lên da.'
            }
        ],

        // 12 DỊCH VỤ PHÂN LOẠI CHÍNH XÁC THEO 4 DANH MỤC YÊU CẦU
        services: [
            // Nhóm 1: Y Tế & Chăm Sóc Sức Khỏe (5 dịch vụ)
            {
                id: 1,
                name: 'Khám Sức Khỏe Tổng Quát & Tầm Soát Bệnh Lý Thú Cưng',
                price: 250000,
                duration: '45 - 60 phút',
                expert: 'ThS. Bác sĩ Thú y chuyên khoa Nội',
                doctor: 'ThS. BS Nguyễn Minh Quân',
                category: 'Y Tế & Chăm Sóc Sức Khỏe',
                img: 'https://images.unsplash.com/photo-1628009368231-7bb7cfcb0def?auto=format&fit=crop&w=600&q=80', image: 'https://images.unsplash.com/photo-1628009368231-7bb7cfcb0def?auto=format&fit=crop&w=600&q=80',
                image: 'https://images.unsplash.com/photo-1628009368231-7bb7cfcb0def?auto=format&fit=crop&w=600&q=80',
                desc: 'Quy trình kiểm tra toàn diện 12 cơ quan trọng yếu: tim phổi, răng miệng, mắt tai, ổ bụng, xương khớp, huyết áp và kiểm tra ký sinh trùng da lông.',
                description: 'Quy trình kiểm tra toàn diện 12 cơ quan trọng yếu.',
                rating: 4.9,
                reviewsCount: 312,
                icon: 'fa-solid fa-stethoscope',
                tags: ['12 cơ quan', 'Khám lâm sàng', 'Sổ sức khỏe'],
                steps: [
                    { title: 'Thu thập tiền sử bệnh & cân đo chỉ số sinh tồn', desc: 'Đo thân nhiệt, huyết áp, cân nặng, nhịp tim và nghe phổi bằng ống nghe chuyên dụng.' },
                    { title: 'Khám lâm sàng chi tiết mắt - tai - miệng', desc: 'Nội soi ống tai, kiểm tra giác mạc và đánh giá mức độ vôi răng hay viêm nướu.' },
                    { title: 'Sờ nắn ổ bụng & kiểm tra hệ vận động khớp', desc: 'Đánh giá gan lách thận bàng quang và phản xạ các khớp xương chi.' },
                    { title: 'Soi tươi da lông kiểm tra nấm & ghẻ Demodex', desc: 'Lấy mẫu biểu bì kiểm tra dưới kính hiển vi quang học độ phóng đại lớn.' },
                    { title: 'Tư vấn phác đồ phòng bệnh & cấp sổ theo dõi', desc: 'Bác sĩ phân tích kết quả, lập phác đồ dinh dưỡng và chế độ tiêm phòng tối ưu.' }
                ]
            },
            {
                id: 2,
                name: 'Tiêm Chủng Vắc-xin Phòng Bệnh Đa Giá Nhập Khẩu (Chó & Mèo)',
                price: 220000,
                duration: '30 phút',
                expert: 'Bác sĩ Thú y chính quy',
                doctor: 'BS Trần Thu Hà',
                category: 'Y Tế & Chăm Sóc Sức Khỏe',
                img: 'https://images.unsplash.com/photo-1576201836106-db1758fd1c97?auto=format&fit=crop&w=600&q=80', image: 'https://images.unsplash.com/photo-1576201836106-db1758fd1c97?auto=format&fit=crop&w=600&q=80',
                image: 'https://images.unsplash.com/photo-1576201836106-db1758fd1c97?auto=format&fit=crop&w=600&q=80',
                desc: 'Tiêm phòng vắc-xin chính hãng (Nobivac, Zoetis) phòng 7 bệnh nguy hiểm trên chó và 4 bệnh trên mèo. Được lưu trữ trong hệ thống tủ lạnh bảo quản chuẩn GSP y tế.',
                description: 'Tiêm phòng vắc-xin chính hãng lưu trữ chuẩn GSP y tế.',
                rating: 5.0,
                reviewsCount: 450,
                icon: 'fa-solid fa-syringe',
                tags: ['Chuẩn GSP', 'Khám sàng lọc', 'Bảo hiểm phản vệ'],
                steps: [
                    { title: 'Khám sàng lọc trước tiêm', desc: 'Đo thân nhiệt và xác nhận thể trạng hoàn toàn khỏe mạnh, không sốt, không ủ bệnh.' },
                    { title: 'Kiểm tra tem mã lô & hạn sử dụng vắc-xin', desc: 'Khách hàng trực tiếp đối chiếu tem niêm phong và hạn sử dụng của lọ thuốc.' },
                    { title: 'Thực hiện tiêm dưới da chuẩn kỹ thuật không đau', desc: 'Sát khuẩn kỹ càng, sử dụng kim tiêm siêu nhỏ hạn chế tối đa cảm giác nhói.' },
                    { title: 'Theo dõi phản ứng sốc phản vệ 15 phút tại chỗ', desc: 'Bé được nghỉ ngơi tại phòng chờ có điều hòa và bác sĩ túc trực quan sát.' },
                    { title: 'Dán tem vào sổ tiêm & cài đặt lịch nhắc hẹn', desc: 'Cấp chứng nhận tiêm phòng và gửi tin nhắn SMS nhắc lịch tái chủng tự động.' }
                ]
            },
            {
                id: 3,
                name: 'Xét Nghiệm Máu Tổng Quát 18 Chỉ Số & Test Nhanh Bệnh Truyền Nhiễm',
                price: 380000,
                duration: '30 - 45 phút lấy kết quả ngay',
                expert: 'Kỹ thuật viên Xét nghiệm Y khoa',
                doctor: 'KTV Xét nghiệm Thú y',
                category: 'Y Tế & Chăm Sóc Sức Khỏe',
                img: 'https://images.unsplash.com/photo-1579154204601-01588f351e67?auto=format&fit=crop&w=600&q=80', image: 'https://images.unsplash.com/photo-1579154204601-01588f351e67?auto=format&fit=crop&w=600&q=80',
                image: 'https://images.unsplash.com/photo-1579154204601-01588f351e67?auto=format&fit=crop&w=600&q=80',
                desc: 'Hệ thống máy xét nghiệm huyết học và sinh hóa tự động IDEXX (Mỹ) cho kết quả chính xác 99.9% chỉ trong 15 phút, phát hiện sớm suy thận, viêm tụy, Care, Parvo, FIP.',
                description: 'Máy xét nghiệm sinh hóa tự động IDEXX Mỹ lấy kết quả sau 15p.',
                rating: 4.9,
                reviewsCount: 188,
                icon: 'fa-solid fa-vial-virus',
                tags: ['Máy IDEXX Mỹ', '15 phút', 'Độ chính xác 99.9%'],
                steps: [
                    { title: 'Lấy mẫu máu tĩnh mạch êm ái', desc: 'Kỹ thuật viên thao tác chuẩn xác, lượng máu lấy rất nhỏ không gây mệt cho bé.' },
                    { title: 'Chạy máy huyết học tự động 18 chỉ số (CBC)', desc: 'Kiểm tra bạch cầu (nhiễm trùng), hồng cầu (thiếu máu), tiểu cầu.' },
                    { title: 'Đo sinh hóa chức năng gan, thận và đường huyết', desc: 'Đánh giá nồng độ men gan ALT, Creatinine, BUN, Glucose máu.' },
                    { title: 'Thực hiện test nhanh kháng nguyên bệnh truyền nhiễm', desc: 'Kit test chuyên biệt phát hiện virus Parvo, Care, Giảm bạch cầu (FPV).' },
                    { title: 'Bác sĩ giải thích tường tận từng chỉ số bất thường', desc: 'Đưa ra lời khuyên dinh dưỡng hoặc phác đồ can thiệp kịp thời.' }
                ]
            },
            {
                id: 4,
                name: 'Siêu Âm Màu 4D & Chụp X-Quang Kỹ Thuật Số (DR) Tận Nơi',
                price: 300000,
                duration: '40 phút',
                expert: 'Bác sĩ Chẩn đoán Hình ảnh Thú y',
                doctor: 'BS CĐHA Thú y',
                category: 'Y Tế & Chăm Sóc Sức Khỏe',
                img: 'https://images.unsplash.com/photo-1516549655169-df83a0774514?auto=format&fit=crop&w=600&q=80', image: 'https://images.unsplash.com/photo-1516549655169-df83a0774514?auto=format&fit=crop&w=600&q=80',
                image: 'https://images.unsplash.com/photo-1516549655169-df83a0774514?auto=format&fit=crop&w=600&q=80',
                desc: 'Máy siêu âm Doppler màu hiện đại chẩn đoán thai kỳ, sỏi bàng quang, khối u và máy X-quang kỹ thuật số liều phóng xạ thấp kiểm tra xương khớp.',
                description: 'Máy siêu âm Doppler màu hiện đại và X-quang kỹ thuật số.',
                rating: 4.8,
                reviewsCount: 142,
                icon: 'fa-solid fa-x-ray',
                tags: ['Doppler màu 4D', 'X-quang DR', 'Ảnh số qua App'],
                steps: [
                    { title: 'Chuẩn bị tư thế và cạo lông vùng kiểm tra', desc: 'Vệ sinh da và bôi gel siêu âm chuyên dụng không gây kích ứng.' },
                    { title: 'Quét siêu âm Doppler đánh giá chi tiết các tạng', desc: 'Đo kích thước tim thận, kiểm tra tuần hoàn máu và đếm số lượng thai nhi.' },
                    { title: 'Chụp phim X-quang các tư thế chuẩn', desc: 'Đánh giá dị vật đường tiêu hóa, gãy xương hoặc thoát vị đĩa đệm.' },
                    { title: 'Hội chẩn hình ảnh với bác sĩ chuyên khoa', desc: 'Phân tích bất thường và lập bản báo cáo chẩn đoán hình ảnh chuẩn xác.' },
                    { title: 'Trả file ảnh kỹ thuật số chất lượng cao qua App', desc: 'Khách hàng có thể lưu trữ và xem lại hình ảnh trên hồ sơ bệnh án điện tử.' }
                ]
            },
            {
                id: 5,
                name: 'Lấy Cao Răng Siêu Âm Không Đau & Đánh Bóng Men Răng',
                price: 320000,
                duration: '60 phút',
                expert: 'Bác sĩ Nha khoa Thú y',
                doctor: 'BS Nha khoa Thú y',
                category: 'Y Tế & Chăm Sóc Sức Khỏe',
                img: 'https://images.unsplash.com/photo-1583511655857-d19b40a7a54e?auto=format&fit=crop&w=600&q=80', image: 'https://images.unsplash.com/photo-1583511655857-d19b40a7a54e?auto=format&fit=crop&w=600&q=80',
                image: 'https://images.unsplash.com/photo-1583511655857-d19b40a7a54e?auto=format&fit=crop&w=600&q=80',
                desc: 'Sử dụng đầu rung siêu âm tần số cao bóc tách nhẹ nhàng mảng bám vôi răng dưới nướu, chữa dứt điểm viêm lợi và mùi hôi miệng kéo dài.',
                description: 'Đầu rung siêu âm tần số cao bóc tách mảng bám không đau.',
                rating: 4.9,
                reviewsCount: 210,
                icon: 'fa-solid fa-tooth',
                tags: ['Sóng siêu âm', 'Đánh bóng men', 'Khử hôi miệng'],
                steps: [
                    { title: 'Thăm khám mức độ viêm nướu & tiền mê nhẹ', desc: 'Tiền mê an toàn bằng khí mê Isoflurane giúp bé nằm yên không lo sợ.' },
                    { title: 'Lấy mảng bám bằng máy siêu âm nước ấm', desc: 'Làm sạch triệt để từng kẽ răng và túi nha chu mà không mòn men răng.' },
                    { title: 'Đánh bóng bề mặt răng bằng paste nha khoa', desc: 'Tạo bề mặt nhẵn bóng ngăn ngừa thức ăn và vi khuẩn tái bám dính.' },
                    { title: 'Xịt gel kháng khuẩn sinh học thảo dược', desc: 'Làm dịu mô nướu, hỗ trợ tái tạo niêm mạc miệng tổn thương.' },
                    { title: 'Hướng dẫn chủ nuôi chăm sóc răng tại nhà', desc: 'Tư vấn loại gel đánh răng enzym và đồ gặm làm sạch mảng bám.' }
                ]
            },

            // Nhóm 2: Cấp Cứu & Điều Trị Chuyên Sâu (3 dịch vụ)
            {
                id: 6,
                name: 'Cấp Cứu Thú Y 24/7 & Hồi Sức Tích Cực (ICU)',
                price: 500000,
                duration: 'Phục vụ 24/24h',
                expert: 'Đội ngũ Bác sĩ Cấp cứu & Ngoại khoa thường trực',
                doctor: 'BS Đỗ Hoàng Nam (Đội trưởng ICU)',
                category: 'Cấp Cứu & Điều Trị Chuyên Sâu',
                img: 'https://images.unsplash.com/photo-1583337130417-3346a1be7dee?auto=format&fit=crop&w=600&q=80', image: 'https://images.unsplash.com/photo-1583337130417-3346a1be7dee?auto=format&fit=crop&w=600&q=80',
                image: 'https://images.unsplash.com/photo-1583337130417-3346a1be7dee?auto=format&fit=crop&w=600&q=80',
                desc: 'Phòng cấp cứu vô trùng trang bị máy thở oxy cao áp, máy sốc tim, monitor theo dõi huyết động học và đội xe cấp cứu cơ động đón tận nhà bất kể ngày đêm.',
                description: 'Phòng cấp cứu vô trùng trang bị máy thở oxy cao áp 24/7.',
                rating: 5.0,
                reviewsCount: 165,
                icon: 'fa-solid fa-truck-medical',
                tags: ['Trực 24/7', 'Thở oxy cao áp', 'Monitor ICU'],
                steps: [
                    { title: 'Tiếp nhận khẩn cấp & phân loại bệnh tình (Triage)', desc: 'Xác định nhanh tình trạng suy hô hấp, xuất huyết, ngộ độc hay đa chấn thương.' },
                    { title: 'Thiết lập đường truyền tĩnh mạch & hỗ trợ oxy', desc: 'Đặt catheter ven ngay lập tức, truyền dịch cân bằng điện giải và thở oxy buồng kín.' },
                    { title: 'Xét nghiệm cấp cứu tại giường & Chụp X-quang/Siêu âm', desc: 'Đọc kết quả khí máu và hình ảnh chẩn đoán trong vòng 5-10 phút.' },
                    { title: 'Phẫu thuật khẩn cấp hoặc điều trị nội trú ICU', desc: 'Chuyển thẳng vào phòng mổ áp lực dương hoặc lồng hồi sức kiểm soát nhiệt ẩm.' },
                    { title: 'Báo cáo diễn tiến sức khỏe liên tục cho gia đình', desc: 'Cập nhật tình trạng qua Zalo/Camera giám sát lồng bệnh 24/24.' }
                ]
            },
            {
                id: 7,
                name: 'Phẫu Thuật Triệt Sản Nội Soi An Toàn Vi Phẫu (Chó & Mèo)',
                price: 650000,
                duration: '120 phút',
                expert: 'Bác sĩ Ngoại khoa trưởng ca',
                doctor: 'BS Ngoại khoa Thú y',
                category: 'Cấp Cứu & Điều Trị Chuyên Sâu',
                img: 'https://images.unsplash.com/photo-1579684385127-1ef15d508118?auto=format&fit=crop&w=600&q=80', image: 'https://images.unsplash.com/photo-1579684385127-1ef15d508118?auto=format&fit=crop&w=600&q=80',
                image: 'https://images.unsplash.com/photo-1579684385127-1ef15d508118?auto=format&fit=crop&w=600&q=80',
                desc: 'Phương pháp vi phẫu đường mổ siêu nhỏ (dưới 1cm) hạn chế đau đớn, không chảy máu, khâu thẩm mỹ chỉ tự tiêu không cần quay lại cắt chỉ.',
                description: 'Phương pháp vi phẫu đường mổ siêu nhỏ chỉ tự tiêu.',
                rating: 5.0,
                reviewsCount: 280,
                icon: 'fa-solid fa-kit-medical',
                tags: ['Vi phẫu < 1cm', 'Chỉ tự tiêu', 'Gây mê Isoflurane'],
                steps: [
                    { title: 'Xét nghiệm máu kiểm tra đông máu & chức năng gan thận', desc: 'Đảm bảo bé đủ điều kiện chịu mê an toàn tuyệt đối 100%.' },
                    { title: 'Gây mê đa mô thức bằng máy thở Isoflurane hiện đại', desc: 'Theo dõi nhịp tim, nồng độ oxy trong máu liên tục suốt ca mổ.' },
                    { title: 'Tiến hành phẫu thuật trong phòng vô trùng tuyệt đối', desc: 'Dụng cụ tiệt trùng Autoclave, bác sĩ phẫu thuật mặc áo vô khuẩn.' },
                    { title: 'Khâu chỉ thẩm mỹ tự tiêu giấu vết mổ', desc: 'Không để lại vết sẹo lồi, thú cưng không cần đeo vòng chống liếm quá lâu.' },
                    { title: 'Hồi tỉnh tại phòng chăm sóc hậu phẫu êm dịu', desc: 'Tiêm thuốc giảm đau 24h và cấp thuốc uống chống viêm tại nhà.' }
                ]
            },
            {
                id: 8,
                name: 'Vật Lý Trị Liệu & Phục Hồi Chức Năng Cột Sống - Khớp',
                price: 300000,
                duration: '60 phút',
                expert: 'Bác sĩ Phục hồi Chức năng Thú y',
                doctor: 'BS PHCN Thú y',
                category: 'Cấp Cứu & Điều Trị Chuyên Sâu',
                img: 'https://images.unsplash.com/photo-1543466835-00a7907e9de1?auto=format&fit=crop&w=600&q=80', image: 'https://images.unsplash.com/photo-1543466835-00a7907e9de1?auto=format&fit=crop&w=600&q=80',
                image: 'https://images.unsplash.com/photo-1543466835-00a7907e9de1?auto=format&fit=crop&w=600&q=80',
                desc: 'Liệu trình vật lý trị liệu laser giảm đau sâu, thủy trị liệu bồn bơi nước ấm và châm cứu phục hồi phản xạ thần kinh cho các bé bị liệt 2 chân sau, thoái hóa khớp.',
                description: 'Laser giảm đau sâu, thủy trị liệu và châm cứu phục hồi khớp.',
                rating: 4.8,
                reviewsCount: 95,
                icon: 'fa-solid fa-bone',
                tags: ['Laser trị liệu', 'Thủy trị liệu', 'Phục hồi khớp'],
                steps: [
                    { title: 'Đánh giá thang điểm đau & mức độ vận động', desc: 'Kiểm tra phản xạ cơ bắp, độ co duỗi khớp và mức độ tổn thương thần kinh.' },
                    { title: 'Chiếu tia Laser cường độ thấp giảm viêm sâu', desc: 'Tăng cường tuần hoàn máu nuôi dưỡng mô sụn và cắt đứt cơn đau cơ.' },
                    { title: 'Thủy trị liệu (Hydrotherapy) trên máy chạy bộ dưới nước', desc: 'Nước nâng đỡ trọng lượng cơ thể giúp bé tập bước đi mà không áp lực lên xương.' },
                    { title: 'Xoa bóp nắn chỉnh cơ và kéo giãn nhẹ nhàng', desc: 'Chống teo cơ, duy trì độ dẻo dai của gân dây chằng.' },
                    { title: 'Bài tập phục hồi tại nhà cùng chủ nuôi', desc: 'Hướng dẫn các động tác mát-xa và dụng cụ hỗ trợ xe lăn nếu cần thiết.' }
                ]
            },

            // Nhóm 3: Spa & Làm Đẹp (2 dịch vụ)
            {
                id: 9,
                name: 'Gói Spa & Grooming Cắt Tỉa Lông Tạo Kiểu Toàn Diện',
                price: 350000,
                duration: '120 - 150 phút',
                expert: 'Master Groomer & Kỹ thuật viên cao cấp',
                doctor: 'Master Groomer & KTV cao cấp',
                category: 'Spa & Làm Đẹp',
                img: 'https://images.unsplash.com/photo-1516734212186-a967f81ad0d7?auto=format&fit=crop&w=600&q=80', image: 'https://images.unsplash.com/photo-1516734212186-a967f81ad0d7?auto=format&fit=crop&w=600&q=80',
                image: 'https://images.unsplash.com/photo-1516734212186-a967f81ad0d7?auto=format&fit=crop&w=600&q=80',
                desc: 'Gói chăm sóc sắc đẹp đẳng cấp nhất cho bé cưng: tắm sục ozone thải độc da, sấy chải bông phồng, cắt móng mài góc tròn, vệ sinh nhổ lông tai và cắt tỉa lông tạo kiểu theo chuẩn dáng giống loài.',
                description: 'Gói chăm sóc sắc đẹp đẳng cấp nhất cho bé cưng.',
                rating: 5.0,
                reviewsCount: 520,
                icon: 'fa-solid fa-scissors',
                tags: ['Chuẩn 5 bước', 'Bồn sục Ozone', 'Tạo kiểu dáng chuẩn'],
                steps: [
                    { title: 'Kiểm tra da lông & tư vấn form dáng', desc: 'Kiểm tra tình trạng búi lông, ve rận, nấm và tư vấn dáng cắt tỉa phù hợp.' },
                    { title: 'Vệ sinh sơ bộ chuyên sâu', desc: 'Cắt mài móng không chảy máu, nhổ sạch lông tai, cạo lông đệm chân và vệ sinh hậu môn.' },
                    { title: 'Tắm bồn sục Ozone thư giãn 2 lần', desc: 'Dùng dầu gội hữu cơ nhập khẩu khử mùi, massage giải tỏa căng thẳng và ủ xả phục hồi lông.' },
                    { title: 'Sấy ion âm & chải tơi lông chuyên nghiệp', desc: 'Sấy gió ấm bảo vệ da, chải gỡ rối hoàn toàn và đánh bông lớp lông lót.' },
                    { title: 'Cắt tỉa tạo kiểu nghệ thuật & xịt tinh dầu', desc: 'Master Groomer tỉa thủ công từng góc cạnh sắc sảo và xịt tinh dầu dưỡng lông.' }
                ]
            },
            {
                id: 10,
                name: 'Tắm Trị Liệu Trị Nấm & Viêm Da Chuyên Sâu Bằng Dược Thảo',
                price: 280000,
                duration: '90 phút',
                expert: 'Kỹ thuật viên Da liễu Thú y',
                doctor: 'KTV Da liễu Thú y',
                category: 'Spa & Làm Đẹp',
                img: 'https://images.unsplash.com/photo-1535294435445-d7249524ef2e?auto=format&fit=crop&w=600&q=80', image: 'https://images.unsplash.com/photo-1535294435445-d7249524ef2e?auto=format&fit=crop&w=600&q=80',
                image: 'https://images.unsplash.com/photo-1535294435445-d7249524ef2e?auto=format&fit=crop&w=600&q=80',
                desc: 'Phác đồ điều trị dứt điểm các bệnh lý da liễu: nấm Microsporum, viêm da Demodex, viêm nang lông có mủ và vảy gàu ngứa ngáy dữ dội.',
                description: 'Phác đồ điều trị dứt điểm các bệnh lý da liễu và nấm ngứa.',
                rating: 4.9,
                reviewsCount: 175,
                icon: 'fa-solid fa-shower',
                tags: ['Davis 4%', 'Giảm ngứa tức thì', 'Diệt bào tử nấm'],
                steps: [
                    { title: 'Cạo sạch vùng lông tổn thương khu trú', desc: 'Tạo sự thông thoáng để thuốc tiếp xúc trực tiếp vào ổ nấm/vi khuẩn.' },
                    { title: 'Tắm xả bằng nước ấm ion hóa loại bỏ tế bào chết', desc: 'Làm mềm vảy gàu và rửa trôi chất nhờn tích tụ trên bề mặt da.' },
                    { title: 'Ủ dầu tắm dược liệu trị nấm Davis Chlorhexidine 15 phút', desc: 'Hoạt chất thấm sâu tiêu diệt bào tử nấm và vi khuẩn gây mủ.' },
                    { title: 'Ngâm bồn thảo dược phục hồi hàng rào bảo vệ da', desc: 'Chiết xuất yến mạch và tràm trà giúp giảm ngứa tức thì.' },
                    { title: 'Sấy khô bằng lồng sấy gió nhẹ & xịt dưỡng ẩm', desc: 'Không làm khô rát da, phục hồi nang lông mọc lại nhanh chóng.' }
                ]
            },

            // Nhóm 4: Lưu Trú & Tiện Ích (2 dịch vụ)
            {
                id: 11,
                name: 'Khách Sạn Thú Cưng Pet Hotel Đẳng Cấp 5 Sao (Có Camera 24/7)',
                price: 200000,
                duration: 'Tính theo ngày (24 giờ)',
                expert: 'Quản gia thú cưng & Bác sĩ túc trực',
                doctor: 'KTV Quản gia Pet Hotel',
                category: 'Lưu Trú & Tiện Ích',
                img: 'https://images.unsplash.com/photo-1541781774459-bb2af2f05b55?auto=format&fit=crop&w=600&q=80', image: 'https://images.unsplash.com/photo-1541781774459-bb2af2f05b55?auto=format&fit=crop&w=600&q=80',
                image: 'https://images.unsplash.com/photo-1541781774459-bb2af2f05b55?auto=format&fit=crop&w=600&q=80',
                desc: 'Phòng lưu trú riêng biệt máy lạnh 24/7, lọc không khí ion âm diệt khuẩn. Khách hàng có tài khoản xem camera riêng của phòng bé bất kỳ lúc nào.',
                description: 'Phòng lưu trú riêng biệt máy lạnh 24/7 kèm camera xem trực tiếp.',
                rating: 4.9,
                reviewsCount: 340,
                icon: 'fa-solid fa-hotel',
                tags: ['Camera 24/7', 'Điều hòa riêng', 'Dinh dưỡng 3 bữa'],
                steps: [
                    { title: 'Tiếp nhận & kiểm tra sức khỏe ban đầu', desc: 'Xác nhận sổ tiêm ngừa, kiểm tra ve rận và lập thực đơn ăn uống theo thói quen của bé.' },
                    { title: 'Nhận phòng VIP riêng biệt khử khuẩn bằng tia UV', desc: 'Trang bị nệm êm ái, khay cát riêng biệt và đồ chơi yêu thích.' },
                    { title: 'Chế độ dinh dưỡng 3 bữa tiêu chuẩn quốc tế', desc: 'Phục vụ hạt cao cấp Royal Canin/Orijen kèm pate tươi nấu trong ngày.' },
                    { title: 'Giờ vận động vui chơi sân vườn 2 lần/ngày', desc: 'Nhân viên dắt bé dạo chơi và tương tác tại khu vận động trong nhà sạch sẽ.' },
                    { title: 'Báo cáo video & nhật ký chăm sóc hàng ngày', desc: 'Gửi clip ăn uống, sinh hoạt và tặng gói tắm sấy trước khi check-out đón về.' }
                ]
            },
            {
                id: 12,
                name: 'Đưa Đón Thú Cưng Khám Bệnh & Spa Tận Cửa Bằng Xe Chuyên Dụng (Pet Taxi)',
                price: 150000,
                duration: 'Theo lịch hẹn khách đặt',
                expert: 'Tài xế chuyên trách & Nhân viên an toàn thú cưng',
                doctor: 'Đội xe Pet Taxi Cơ Động',
                category: 'Lưu Trú & Tiện Ích',
                img: 'https://images.unsplash.com/photo-1522276498395-f4f68f7f8454?auto=format&fit=crop&w=600&q=80', image: 'https://images.unsplash.com/photo-1522276498395-f4f68f7f8454?auto=format&fit=crop&w=600&q=80',
                image: 'https://images.unsplash.com/photo-1522276498395-f4f68f7f8454?auto=format&fit=crop&w=600&q=80',
                desc: 'Xe ô tô cứu thương & đưa đón thú cưng chuyên dụng, khoang xe rộng rãi có điều hòa mát lạnh, lồng vận chuyển êm ái, dây an toàn chuyên dụng và tài xế am hiểu tâm lý động vật.',
                description: 'Xe ô tô chuyên dụng đưa đón thú cưng tận nhà an toàn chu đáo.',
                rating: 4.8,
                reviewsCount: 160,
                icon: 'fa-solid fa-taxi',
                tags: ['Đón tận cửa', 'Lồng chuyên dụng', 'Bật nhạc thiền thư giãn'],
                steps: [
                    { title: 'Nhận lịch hẹn & xác nhận địa chỉ đón trả', desc: 'Hệ thống gửi định vị xe và thời gian tài xế có mặt chuẩn xác từng phút.' },
                    { title: 'Đón bé tận cửa và kiểm tra dây đeo an toàn', desc: 'Nhân viên đưa bé vào lồng vận chuyển chuyên dụng êm ái và sạch sẽ.' },
                    { title: 'Di chuyển êm ái với điều hòa khoang riêng', desc: 'Bật nhạc thiền tần số thấp giúp thú cưng thư giãn, không bị say xe.' },
                    { title: 'Bàn giao trực tiếp cho Bác sĩ / Groomer tại viện', desc: 'Gửi video check-in khi bé đã đến nơi an toàn để phụ huynh an tâm.' },
                    { title: 'Đưa bé về tận nhà sau khi hoàn thành dịch vụ', desc: 'Bàn giao kèm sổ sức khỏe, quà tặng và dặn dò của bác sĩ.' }
                ]
            }
        ],
        get servicesList() { return this.services; },
        set servicesList(val) { this.services = val; },

        // 6 Bài viết PetShare360 do Admin đăng tải
        articles: [
            {
                id: 1,
                title: 'Cẩm Nang Dinh Dưỡng Vàng Cho Cún Con Từ 2 Đến 6 Tháng Tuổi',
                author: 'ThS.BS Nguyễn Minh Quân (Viện Trưởng PetCare360)',
                date: '18/10/2026',
                category: 'Dinh dưỡng thú cưng',
                views: 2450,
                likes: 318,
                image: 'https://images.unsplash.com/photo-1543466835-00a7907e9de1?auto=format&fit=crop&w=600&q=80',
                summary: 'Giai đoạn 2-6 tháng tuổi là "thời kỳ vàng" để hoàn thiện khung xương, hệ miễn dịch và phát triển não bộ của cún con. Một chế độ ăn sai lầm có thể dẫn đến dị tật xương suốt đời.',
                content: `
                    <p class="lead font-medium text-slate-700">Trong giai đoạn từ 2 đến 6 tháng tuổi, tốc độ phát triển thể chất của cún con diễn ra nhanh gấp 12 lần so với con người. Đây chính là lúc cơ thể bé cần nguồn năng lượng, canxi và kháng thể tối ưu nhất.</p>
                    <h4 class="font-bold text-slate-800 text-sm mt-3">1. Tỷ lệ dinh dưỡng chuẩn cho cún con đang lớn</h4>
                    <p>Khẩu phần ăn của cún con cần đạt hàm lượng protein thô từ 28% - 32% (nguồn protein dễ hấp thu từ thịt gà, cá hồi hoặc trứng gà), chất béo tốt từ 14% - 18% và tỷ lệ Canxi : Photpho lý tưởng là 1.2 : 1.</p>
                    <h4 class="font-bold text-slate-800 text-sm mt-3">2. Số bữa ăn và lượng thức ăn theo từng tháng tuổi</h4>
                    <ul class="list-disc list-inside space-y-1">
                        <li><strong>Từ 2 - 3 tháng tuổi:</strong> Chia làm 4 bữa nhỏ mỗi ngày. Ngâm mềm với sữa dinh dưỡng KMR.</li>
                        <li><strong>Từ 4 - 6 tháng tuổi:</strong> Giảm xuống 3 bữa/ngày, tập cho bé ăn hạt khô nguyên hạt để sạch răng.</li>
                    </ul>
                    <h4 class="font-bold text-slate-800 text-sm mt-3">3. Những thực phẩm TUYỆT ĐỐI CẤM kỵ</h4>
                    <p class="text-rose-600 font-semibold">Sô cô la, hành tỏi, nho tươi/nho khô, xương ống động vật đã nấu chín và chất ngọt nhân tạo Xylitol.</p>
                `
            },
            {
                id: 2,
                title: 'Nhận Biết Dấu Hiệu Trầm Cảm & Căng Thẳng Ở Mèo Nuôi Trong Nhà',
                author: 'BS Trần Thu Hà (Chuyên gia Hành vi Động vật)',
                date: '15/10/2026',
                category: 'Hành vi & Tâm lý',
                views: 1890,
                likes: 245,
                image: 'https://images.unsplash.com/photo-1514888286974-6c03e2ca1dba?auto=format&fit=crop&w=600&q=80',
                summary: 'Mèo là bậc thầy giấu giếm cảm xúc và cơn đau. Nếu không chú ý các biểu hiện tinh tế, chủ nuôi có thể bỏ qua tình trạng stress nặng dẫn đến chứng viêm bàng quang vô căn nguy hiểm.',
                content: `
                    <p class="lead font-medium text-slate-700">Nhiều người nghĩ rằng mèo sống trong nhà kín là hoàn toàn an toàn và thoải mái. Tuy nhiên, sự nhàm chán hoặc thiếu không gian vận động theo chiều dọc có thể khiến mèo bị căng thẳng trầm trọng.</p>
                    <h4 class="font-bold text-slate-800 text-sm mt-3">1. Các dấu hiệu cảnh báo mèo đang stress</h4>
                    <ul class="list-disc list-inside space-y-1">
                        <li><strong>Liếm lông quá mức:</strong> Bé liếm đến mức rụng trụi lông ở bụng hoặc mặt trong hai chân sau.</li>
                        <li><strong>Đi vệ sinh ngoài khay:</strong> Tiểu bậy lên giường, ghế sofa hoặc góc tường dù trước đó dùng khay ngoan.</li>
                        <li><strong>Thay đổi thói quen ăn uống:</strong> Bỏ ăn hoặc ăn ít hơn 50% khẩu phần bình thường.</li>
                        <li><strong>Thu mình trốn tránh:</strong> Trốn dưới gầm giường, gừ khè khi vuốt ve.</li>
                    </ul>
                    <h4 class="font-bold text-slate-800 text-sm mt-3">2. Giải pháp giải tỏa căng thẳng hiệu quả</h4>
                    <p>Bổ sung thêm trụ cào móng cây cao cạnh cửa sổ, dành 15-20 phút chơi đùa cần câu lông vũ mỗi ngày và xịt pheromone làm dịu (Feliway).</p>
                `
            },
            {
                id: 3,
                title: 'Lịch Tiêm Phòng Vắc-xin & Tẩy Giun Định Kỳ Chuẩn Y Khoa 2026',
                author: 'ThS.BS Nguyễn Minh Quân (Viện Trưởng PetCare360)',
                date: '12/10/2026',
                category: 'Y tế & Phòng bệnh',
                views: 3120,
                likes: 480,
                image: 'https://images.unsplash.com/photo-1576201836106-db1758fd1c97?auto=format&fit=crop&w=600&q=80',
                summary: 'Tiêm chủng đầy đủ là bức tường thành vững chắc nhất bảo vệ thú cưng trước những dịch bệnh truyền nhiễm nguy hiểm gây tử vong cao như Parvovirus, Care hay Dại.',
                content: `
                    <p class="lead font-medium text-slate-700">Rất nhiều chủ nuôi thắc mắc tại sao cún mèo đã tiêm 1 mũi vẫn bị mắc bệnh. Nguyên nhân chính là do chưa hoàn thành đủ phác đồ mũi tiêm cơ sở để hình thành nồng độ kháng thể bảo hộ.</p>
                    <h4 class="font-bold text-slate-800 text-sm mt-3">1. Lịch tiêm chuẩn cho Chó con</h4>
                    <ul class="list-disc list-inside space-y-1">
                        <li><strong>6 - 8 tuần tuổi:</strong> Mũi 1 - Vắc-xin phòng 5 bệnh.</li>
                        <li><strong>10 - 12 tuần tuổi:</strong> Mũi 2 - Vắc-xin phòng 7 bệnh.</li>
                        <li><strong>14 - 16 tuần tuổi:</strong> Mũi 3 - Vắc-xin 7 bệnh nhắc lại + Vắc-xin Dại (bắt buộc).</li>
                        <li><strong>Định kỳ hàng năm:</strong> Nhắc lại 01 mũi 7 bệnh và 01 mũi Dại mỗi 12 tháng.</li>
                    </ul>
                    <h4 class="font-bold text-slate-800 text-sm mt-3">2. Lịch tiêm chuẩn cho Mèo</h4>
                    <ul class="list-disc list-inside space-y-1">
                        <li><strong>8 tuần tuổi:</strong> Mũi 1 - Vắc-xin 4 bệnh mèo.</li>
                        <li><strong>12 tuần tuổi:</strong> Mũi 2 - Vắc-xin 4 bệnh nhắc lại + Vắc-xin Dại.</li>
                        <li><strong>Định kỳ hàng năm:</strong> Nhắc lại 01 mũi 4 bệnh và 01 mũi Dại.</li>
                    </ul>
                `
            },
            {
                id: 4,
                title: 'Kỹ Thuật Chăm Sóc Lông Chống Vón Cục & Bệnh Nấm Da Vào Mùa Mưa',
                author: 'Master Groomer Lê Thanh Hằng',
                date: '08/10/2026',
                category: 'Spa & Chăm sóc lông',
                views: 1640,
                likes: 198,
                image: 'https://images.unsplash.com/photo-1516734212186-a967f81ad0d7?auto=format&fit=crop&w=600&q=80',
                summary: 'Độ ẩm không khí tăng cao vào mùa mưa là điều kiện thuận lợi nhất để vi nấm và vi khuẩn sinh sôi, gây ngứa ngáy dữ dội và vón rối lông ở các giống chó lông dài như Poodle, Corgi, Samoyed.',
                content: `
                    <p class="lead font-medium text-slate-700">Khi lông bị ẩm ướt kết hợp với bụi bẩn, các sợi lông sẽ bện chặt lại tạo thành các búi lông rối sát da. Dưới lớp búi lông này, da bị bí khí, ẩm mốc và phát sinh nấm da rất nhanh chóng.</p>
                    <h4 class="font-bold text-slate-800 text-sm mt-3">1. Nguyên tắc sấy khô tuyệt đối sau khi dạo mưa</h4>
                    <p>Mỗi khi bé đi dạo dính mưa về, phải lau sạch 4 bàn chân bằng khăn khô và dùng máy sấy ấm sấy kỹ phần đệm chân, bụng và nách. Tuyệt đối không để lông tự khô tự nhiên.</p>
                    <h4 class="font-bold text-slate-800 text-sm mt-3">2. Cách chải lông đúng kỹ thuật</h4>
                    <p>Dùng lược ghim (Slicker Brush) chải từng lớp lông mỏng từ trong chân lông ra ngoài. Dùng xịt gỡ rối chuyên dụng trước khi chải để không làm rách da bé.</p>
                `
            },
            {
                id: 5,
                title: 'Sơ Cứu Khẩn Cấp Tại Nhà Khi Thú Cưng Bị Hóc Dị Vật Hoặc Ngộ Độc',
                author: 'BS Đỗ Hoàng Nam (Đội Trưởng Cấp Cứu 24/7)',
                date: '03/10/2026',
                category: 'Cấp cứu & An toàn',
                views: 2980,
                likes: 512,
                image: 'https://images.unsplash.com/photo-1583337130417-3346a1be7dee?auto=format&fit=crop&w=600&q=80',
                summary: 'Thời gian vàng cứu sống thú cưng khi bị tắc nghẽn đường thở chỉ tính bằng vài phút. Hãy ghi nhớ thủ thuật Heimlich dành riêng cho thú cưng để xử trí kịp thời trước khi đến bệnh viện.',
                content: `
                    <p class="lead font-medium text-slate-700">Thú cưng thường có thói quen gặm nhấm đồ chơi nhỏ, xương hoặc tò mò liếm phải hóa chất lau sàn. Biết cách xử lý sơ cứu tại chỗ sẽ quyết định tính mạng của bé.</p>
                    <h4 class="font-bold text-slate-800 text-sm mt-3">1. Thủ thuật Heimlich khi thú cưng bị hóc dị vật khó thở</h4>
                    <ul class="list-disc list-inside space-y-1">
                        <li><strong>Dành cho cún/mèo nhỏ:</strong> Bế bé dốc đầu xuống 45 độ, dùng lòng bàn tay vỗ dứt khoát 4-5 lần vào giữa hai xương bả vai.</li>
                        <li><strong>Dành cho cún lớn:</strong> Ôm vòng qua eo, nắm một tay thành nắm đấm đặt ngay dưới xương sườn (vùng cơ hoành), ép chặt và giật mạnh hướng lên trên ngực.</li>
                    </ul>
                    <h4 class="font-bold text-slate-800 text-sm mt-3">2. Khi nghi ngờ bé ngộ độc hóa chất</h4>
                    <p class="text-rose-600 font-semibold">GỌI NGAY HOTLINE CẤP CỨU 24/7 (1900 6868). Giữ lại bao bì hóa chất mang theo, KHÔNG tự ý gây nôn nếu bé đã bất tỉnh.</p>
                `
            },
            {
                id: 6,
                title: 'Hướng Dẫn Huấn Luyện Cún Đi Vệ Sinh Đúng Chỗ Trong Vòng 7 Ngày',
                author: 'HLV Huỳnh Anh Tuấn (Trung Tâm Huấn Luyện K9)',
                date: '28/09/2026',
                category: 'Huấn luyện & Kỹ năng',
                views: 2150,
                likes: 367,
                image: 'https://images.unsplash.com/photo-1583511655857-d19b40a7a54e?auto=format&fit=crop&w=600&q=80',
                summary: 'Bí quyết dạy cún đi vệ sinh đúng khay vệ sinh hoặc bồn cầu cực kỳ nhẹ nhàng bằng phương pháp củng cố tích cực (Positive Reinforcement), tuyệt đối không la mắng hay đánh đập.',
                content: `
                    <p class="lead font-medium text-slate-700">Nhiều người có thói quen dí mũi cún vào bãi tiểu khi bé đi sai chỗ để trừng phạt. Hành động này hoàn toàn sai khoa học và chỉ khiến cún sợ hãi, lén lút đi vệ sinh vào góc khuất.</p>
                    <h4 class="font-bold text-slate-800 text-sm mt-3">1. Bắt trúng "khung giờ vàng" đi vệ sinh của cún</h4>
                    <p>Cún có nhu cầu đi vệ sinh vào 3 thời điểm: Ngay sau khi ngủ dậy, trong vòng 15-20 phút sau khi ăn no, và sau khi nô đùa mệt mỏi.</p>
                    <h4 class="font-bold text-slate-800 text-sm mt-3">2. Các bước thực hiện trong 7 ngày</h4>
                    <ul class="list-disc list-inside space-y-1">
                        <li><strong>Bước 1:</strong> Bố trí khay cố định, thấm một chút nước tiểu của bé vào tấm lót tạo mùi quen thuộc.</li>
                        <li><strong>Bước 2:</strong> Vào thời điểm vàng, dẫn cún đến khay với khẩu lệnh ngắn ("Đi tè đi").</li>
                        <li><strong>Bước 3:</strong> Khen thưởng tức thì! Thưởng ngay 1 viên bánh thưởng thơm ngon khi bé đi đúng chỗ.</li>
                    </ul>
                `
            }
        ],
        get petshareArticles() { return this.articles; },
        set petshareArticles(val) { this.articles = val; },

        // 5 Câu hỏi FAQ chi tiết
        faqs: [
            {
                q: 'PetCare360 cam kết nguồn gốc xuất xứ và hạn sử dụng sản phẩm như thế nào?',
                question: 'PetCare360 cam kết nguồn gốc xuất xứ và hạn sử dụng sản phẩm như thế nào?',
                a: '100% sản phẩm dinh dưỡng, phụ kiện và mỹ phẩm trên PetCare360 đều được nhập khẩu chính ngạch từ các tập đoàn thú cưng hàng đầu thế giới (Royal Canin, Orijen, Davis, Ciao...). Mỗi lô hàng đều có tem phụ tiếng Việt, mã vạch chống hàng giả và hóa đơn VAT minh bạch. Hạn sử dụng luôn cam kết trên 12 tháng, bảo quản phòng lạnh tiêu chuẩn.',
                answer: '100% sản phẩm dinh dưỡng, phụ kiện và mỹ phẩm trên PetCare360 đều được nhập khẩu chính ngạch từ các tập đoàn thú cưng hàng đầu thế giới (Royal Canin, Orijen, Davis, Ciao...). Mỗi lô hàng đều có tem phụ tiếng Việt, mã vạch chống hàng giả và hóa đơn VAT minh bạch. Hạn sử dụng luôn cam kết trên 12 tháng, bảo quản phòng lạnh tiêu chuẩn.'
            },
            {
                q: 'Đơn hàng được giao trong bao lâu và có hỗ trợ giao hỏa tốc 2 giờ không?',
                question: 'Đơn hàng được giao trong bao lâu và có hỗ trợ giao hỏa tốc 2 giờ không?',
                a: 'Với khu vực nội thành TP. Hồ Chí Minh, PetCare360 hỗ trợ dịch vụ PetShip giao siêu tốc trong vòng 2 giờ (áp dụng từ 08:00 - 20:00 hàng ngày). Các đơn hàng tiêu chuẩn giao trong ngày hoặc 24 giờ. Đơn hàng liên tỉnh được đóng gói cẩn thận 3 lớp và chuyển phát nhanh trong 2-3 ngày làm việc.',
                answer: 'Với khu vực nội thành TP. Hồ Chí Minh, PetCare360 hỗ trợ dịch vụ PetShip giao siêu tốc trong vòng 2 giờ (áp dụng từ 08:00 - 20:00 hàng ngày). Các đơn hàng tiêu chuẩn giao trong ngày hoặc 24 giờ. Đơn hàng liên tỉnh được đóng gói cẩn thận 3 lớp và chuyển phát nhanh trong 2-3 ngày làm việc.'
            },
            {
                q: 'Chính sách đổi trả hàng hóa khi sản phẩm lỗi hoặc thú cưng không hợp khẩu vị?',
                question: 'Chính sách đổi trả hàng hóa khi sản phẩm lỗi hoặc thú cưng không hợp khẩu vị?',
                a: 'PetCare360 áp dụng chính sách 1 đổi 1 hoặc hoàn tiền 100% trong vòng 7 ngày hoàn toàn miễn phí nếu sản phẩm gặp lỗi từ nhà sản xuất, bao bì hư hỏng trong quá trình vận chuyển, hoặc bé cưng không hợp khẩu vị đối với các dòng hạt dinh dưỡng có cam kết đổi vị.',
                answer: 'PetCare360 áp dụng chính sách 1 đổi 1 hoặc hoàn tiền 100% trong vòng 7 ngày hoàn toàn miễn phí nếu sản phẩm gặp lỗi từ nhà sản xuất, bao bì hư hỏng trong quá trình vận chuyển, hoặc bé cưng không hợp khẩu vị đối với các dòng hạt dinh dưỡng có cam kết đổi vị.'
            },
            {
                q: 'Tôi có thể tích điểm thành viên và áp dụng đồng thời voucher freeship cùng voucher giảm giá không?',
                question: 'Tôi có thể tích điểm thành viên và áp dụng đồng thời voucher freeship cùng voucher giảm giá không?',
                a: 'Có! Hệ thống PetCare360 hỗ trợ cộng dồn ưu đãi thông minh: Quý khách được áp dụng đồng thời 01 Voucher Vận chuyển (Freeship lên đến 50K) VÀ 01 Voucher Giảm giá đơn hàng trên cùng một lượt thanh toán. Ngoài ra, mỗi đơn hàng thành công đều được tích lũy 2% - 5% điểm thưởng thăng hạng thành viên VIP.',
                answer: 'Có! Hệ thống PetCare360 hỗ trợ cộng dồn ưu đãi thông minh: Quý khách được áp dụng đồng thời 01 Voucher Vận chuyển (Freeship lên đến 50K) VÀ 01 Voucher Giảm giá đơn hàng trên cùng một lượt thanh toán. Ngoài ra, mỗi đơn hàng thành công đều được tích lũy 2% - 5% điểm thưởng thăng hạng thành viên VIP.'
            },
            {
                q: 'Dịch vụ đưa đón thú cưng PetShip cho Spa và Khách sạn Hotel hoạt động như thế nào?',
                question: 'Dịch vụ đưa đón thú cưng PetShip cho Spa và Khách sạn Hotel hoạt động như thế nào?',
                a: 'Đội xe PetShip chuyên dụng được trang bị lồng vận chuyển êm ái, hệ thống điều hòa nhiệt độ độc lập, camera hành trình và đai an toàn. Nhân viên đưa đón có chứng chỉ xử lý tâm lý thú cưng, chụp ảnh check-in và gửi định vị GPS cho chủ nuôi theo dõi xuyên suốt lộ trình di chuyển.',
                answer: 'Đội xe PetShip chuyên dụng được trang bị lồng vận chuyển êm ái, hệ thống điều hòa nhiệt độ độc lập, camera hành trình và đai an toàn. Nhân viên đưa đón có chứng chỉ xử lý tâm lý thú cưng, chụp ảnh check-in và gửi định vị GPS cho chủ nuôi theo dõi xuyên suốt lộ trình di chuyển.'
            }
        ],
        faqActive: 0,
        get faqList() { return this.faqs; },
        set faqList(val) { this.faqs = val; },

        // 8 Lịch hẹn Admin phong phú
        appointments: [
            {
                id: 'APT-1089',
                customerName: 'Nguyễn Phương Thảo',
                customerPhone: '0988 123 456',
                petName: 'Bơ (Butter)',
                petType: 'Cún Corgi',
                serviceName: 'Gói Spa & Grooming Cắt Tỉa Lông Tạo Kiểu Toàn Diện',
                date: '2026-10-21',
                time: '09:30',
                branch: 'Chi nhánh Quận 7',
                status: 'Đã đặt hẹn',
                notes: 'Bé sợ tiếng sấy to, cần vệ sinh kẽ ngón chân cẩn thận do vừa mới khỏi viêm da.'
            },
            {
                id: 'APT-1088',
                customerName: 'Trần Văn Hoàng',
                customerPhone: '0912 345 678',
                petName: 'Kem Mút',
                petType: 'Mèo ALN',
                serviceName: 'Khám Sức Khỏe Tổng Quát & Tầm Soát Bệnh Lý Thú Cưng',
                date: '2026-10-21',
                time: '10:30',
                branch: 'Chi nhánh Cầu Giấy',
                status: 'Đang tiếp khách',
                notes: 'Bé có dấu hiệu uống nhiều nước hơn bình thường, nhờ bác sĩ kiểm tra chức năng thận.'
            },
            {
                id: 'APT-1087',
                customerName: 'Lê Thị Mai',
                customerPhone: '0977 888 999',
                petName: 'Lu Lu',
                petType: 'Cún Poodle',
                serviceName: 'Tiêm Chủng Vắc-xin Phòng Bệnh Đa Giá Nhập Khẩu',
                date: '2026-10-20',
                time: '14:00',
                branch: 'Chi nhánh Bình Thạnh',
                status: 'Hoàn thành',
                notes: 'Tiêm mũi nhắc lại hàng năm, kiểm tra mắt có ghèn.'
            },
            {
                id: 'APT-1086',
                customerName: 'Phạm Quốc Bảo',
                customerPhone: '0903 555 777',
                petName: 'Miu Miu',
                petType: 'Mèo Ba Tư',
                serviceName: 'Lấy Cao Răng Siêu Âm Không Đau & Đánh Bóng Men Răng',
                date: '2026-10-20',
                time: '16:00',
                branch: 'Chi nhánh Quận 7',
                status: 'Đã đặt hẹn',
                notes: 'Bé khó tính khi đụng vào miệng, cần tiền mê nhẹ an toàn.'
            },
            {
                id: 'APT-1085',
                customerName: 'Đặng Tuấn Anh',
                customerPhone: '0933 222 111',
                petName: 'Rocky',
                petType: 'Chó Golden',
                serviceName: 'Cấp Cứu Thú Y 24/7 & Hồi Sức Tích Cực (ICU)',
                date: '2026-10-20',
                time: '21:15',
                branch: 'Chi nhánh Quận 1',
                status: 'Hoàn thành',
                notes: 'Bé bị sốc nhiệt sau khi chạy bộ, đã hạ sốt và truyền dịch ổn định.'
            },
            {
                id: 'APT-1084',
                customerName: 'Hoàng Minh Đức',
                customerPhone: '0903 111 222',
                petName: 'Bông Lan',
                petType: 'Mèo Xiêm',
                serviceName: 'Khách Sạn Thú Cưng Pet Hotel Đẳng Cấp 5 Sao',
                date: '2026-10-22',
                time: '08:00',
                branch: 'Chi nhánh Quận 7',
                status: 'Đã đặt hẹn',
                notes: 'Gửi bé 3 ngày, cho ăn pate Ciao vị cá ngừ mỗi tối, gửi clip camera hàng ngày.'
            },
            {
                id: 'APT-1083',
                customerName: 'Vũ Thùy Linh',
                customerPhone: '0944 666 888',
                petName: 'Milu',
                petType: 'Chó Pug',
                serviceName: 'Tắm Trị Liệu Trị Nấm & Viêm Da Chuyên Sâu',
                date: '2026-10-19',
                time: '15:00',
                branch: 'Chi nhánh Bình Thạnh',
                status: 'Hoàn thành',
                notes: 'Vùng nách và nếp gấp mặt bị đỏ ngứa, dùng dầu tắm Davis 4%.'
            },
            {
                id: 'APT-1082',
                customerName: 'Đỗ Thị Hạnh',
                customerPhone: '0918 999 123',
                petName: 'Lucky',
                petType: 'Chó Samoyed',
                serviceName: 'Đưa Đón Thú Cưng Khám Bệnh & Spa (Pet Taxi)',
                date: '2026-10-19',
                time: '08:30',
                branch: 'Chi nhánh Quận 1',
                status: 'Hủy hẹn',
                notes: 'Khách bận công tác đột xuất, đã hẹn dời sang tuần sau.'
            }
        ],

        // 8 Đơn hàng Admin
        orders: [
            {
                id: 'ORD-8821',
                customer: 'Nguyễn Phương Thảo',
                date: '2026-10-20',
                items: 'Royal Canin Mini Adult (1kg), Sữa tắm Davis 4%',
                total: 700000,
                totalAmount: 700000,
                paymentMethod: 'Chuyển khoản VietQR',
                status: 'Đã thanh toán',
                branch: 'Q7'
            },
            {
                id: 'ORD-8820',
                customer: 'Hoàng Minh Đức',
                date: '2026-10-20',
                items: 'Orijen Original (2kg), Pate Ciao Churu (gói 20 thanh)',
                total: 1105000,
                totalAmount: 1105000,
                paymentMethod: 'Ví MoMo',
                status: 'Đang vận chuyển',
                branch: 'HN'
            },
            {
                id: 'ORD-8819',
                customer: 'Vũ Thùy Linh',
                date: '2026-10-19',
                items: 'Cát Đậu Nành Cature 6L (x2), Balo Phi Thuyền VIP',
                total: 820000,
                totalAmount: 820000,
                paymentMethod: 'COD khi nhận hàng',
                status: 'Hoàn thành',
                branch: 'BT'
            },
            {
                id: 'ORD-8818',
                customer: 'Trần Văn Hoàng',
                date: '2026-10-19',
                items: 'Viên nhai NexGard Spectra, Hạt Royal Canin Kitten',
                total: 855000,
                totalAmount: 855000,
                paymentMethod: 'Chuyển khoản VietQR',
                status: 'Đã thanh toán',
                branch: 'Q1'
            },
            {
                id: 'ORD-8817',
                customer: 'Lê Thị Mai',
                date: '2026-10-18',
                items: 'Trụ Cào Móng Cat Tree 3 Tầng, Pate Ciao Churu',
                total: 895000,
                totalAmount: 895000,
                paymentMethod: 'Ví MoMo',
                status: 'Hoàn thành',
                branch: 'Q7'
            },
            {
                id: 'ORD-8816',
                customer: 'Phạm Quốc Bảo',
                date: '2026-10-18',
                items: 'Tuýp nhỏ gáy Revolution Plus, Gel dinh dưỡng Virbac',
                total: 680000,
                totalAmount: 680000,
                paymentMethod: 'COD khi nhận hàng',
                status: 'Hoàn thành',
                branch: 'BT'
            },
            {
                id: 'ORD-8815',
                customer: 'Đặng Tuấn Anh',
                date: '2026-10-17',
                items: 'Combo 12 Lon Pate Monge, Cát Cature 6L',
                total: 585000,
                totalAmount: 585000,
                paymentMethod: 'Chuyển khoản VietQR',
                status: 'Hoàn thành',
                branch: 'Q1'
            },
            {
                id: 'ORD-8814',
                customer: 'Đỗ Thị Hạnh',
                date: '2026-10-17',
                items: 'Thức Ăn Hạt Orijen Original (2kg)',
                total: 890000,
                totalAmount: 890000,
                paymentMethod: 'Ví VNPay',
                status: 'Đang vận chuyển',
                branch: 'Q7'
            }
        ],

        // 6 Khách hàng Admin với cột Thú Cưng Đang Nuôi chi tiết
        customers: [
            {
                id: 1,
                name: 'Nguyễn Phương Thảo',
                phone: '0988 123 456',
                email: 'phuongthao.petcare@gmail.com',
                tier: 'Thành viên Vàng',
                petCount: 3,
                pets: 'Bơ (Corgi), Mochi (Mèo ALN), Đậu Đậu (Poodle)',
                petsList: [
                    { name: 'Bơ', breed: 'Corgi', type: 'Chó' },
                    { name: 'Mochi', breed: 'Mèo ALN', type: 'Mèo' },
                    { name: 'Đậu Đậu', breed: 'Poodle', type: 'Chó' }
                ],
                spent: 18500000,
                totalSpent: 18500000,
                points: 3450,
                avatar: 'https://images.unsplash.com/photo-1534528741775-53994a69daeb?auto=format&fit=crop&w=300&q=80',
                createdAt: '15/01/2025'
            },
            {
                id: 2,
                name: 'Hoàng Minh Đức',
                phone: '0903 111 222',
                email: 'minhduc.dev@gmail.com',
                tier: 'Thành viên Kim Cương',
                petCount: 2,
                pets: 'Bông Lan (Mèo Xiêm), Sushi (Chó Shiba)',
                petsList: [
                    { name: 'Bông Lan', breed: 'Mèo Xiêm', type: 'Mèo' },
                    { name: 'Sushi', breed: 'Shiba Inu', type: 'Chó' }
                ],
                spent: 32400000,
                totalSpent: 32400000,
                points: 8200,
                avatar: 'https://images.unsplash.com/photo-1507003211169-0a1dd7228f2d?auto=format&fit=crop&w=300&q=80',
                createdAt: '10/08/2024'
            },
            {
                id: 3,
                name: 'Lê Thị Mai',
                phone: '0977 888 999',
                email: 'maile.design@gmail.com',
                tier: 'Thành viên Bạc',
                petCount: 1,
                pets: 'Lu Lu (Poodle)',
                petsList: [
                    { name: 'Lu Lu', breed: 'Poodle', type: 'Chó' }
                ],
                spent: 4500000,
                totalSpent: 4500000,
                points: 1250,
                avatar: 'https://images.unsplash.com/photo-1494790108377-be9c29b29330?auto=format&fit=crop&w=300&q=80',
                createdAt: '05/06/2025'
            },
            {
                id: 4,
                name: 'Trần Văn Hoàng',
                phone: '0912 345 678',
                email: 'hoang.tran@gmail.com',
                tier: 'Thành viên Vàng',
                petCount: 2,
                pets: 'Kem Mút (Mèo ALN), Milo (Pug)',
                petsList: [
                    { name: 'Kem Mút', breed: 'Mèo ALN', type: 'Mèo' },
                    { name: 'Milo', breed: 'Pug', type: 'Chó' }
                ],
                spent: 14800000,
                totalSpent: 14800000,
                points: 2900,
                avatar: 'https://images.unsplash.com/photo-1500648767791-00dcc994a43e?auto=format&fit=crop&w=300&q=80',
                createdAt: '12/11/2024'
            },
            {
                id: 5,
                name: 'Phạm Quốc Bảo',
                phone: '0903 555 777',
                email: 'bao.pham@vietin.vn',
                tier: 'Thành viên Bạc',
                petCount: 1,
                pets: 'Miu Miu (Mèo Ba Tư)',
                petsList: [
                    { name: 'Miu Miu', breed: 'Mèo Ba Tư', type: 'Mèo' }
                ],
                spent: 6200000,
                totalSpent: 6200000,
                points: 1540,
                avatar: 'https://images.unsplash.com/photo-1472099645785-5658abf4ff4e?auto=format&fit=crop&w=300&q=80',
                createdAt: '22/02/2025'
            },
            {
                id: 6,
                name: 'Đặng Tuấn Anh',
                phone: '0933 222 111',
                email: 'tuananh.dang@gmail.com',
                tier: 'Thành viên Kim Cương',
                petCount: 2,
                pets: 'Rocky (Golden Retriever), Tom (Mèo Mướp)',
                petsList: [
                    { name: 'Rocky', breed: 'Golden', type: 'Chó' },
                    { name: 'Tom', breed: 'Mèo Mướp', type: 'Mèo' }
                ],
                spent: 28900000,
                totalSpent: 28900000,
                points: 7450,
                avatar: 'https://images.unsplash.com/photo-1519085360753-af0119f7cbe7?auto=format&fit=crop&w=300&q=80',
                createdAt: '18/09/2024'
            }
        ],

        // MOCK DATA 6 THÁNG GẦN NHẤT CHO BIỂU ĐỒ DOANH THU (TRIỆU VNĐ)
        revenueMonthlyMock: [
            { month: 'Tháng 5', ecommerceRevenue: 135000000, serviceRevenue: 152000000 },
            { month: 'Tháng 6', ecommerceRevenue: 148000000, serviceRevenue: 168000000 },
            { month: 'Tháng 7', ecommerceRevenue: 162000000, serviceRevenue: 185000000 },
            { month: 'Tháng 8', ecommerceRevenue: 175000000, serviceRevenue: 198000000 },
            { month: 'Tháng 9', ecommerceRevenue: 190000000, serviceRevenue: 220000000 },
            { month: 'Tháng 10', ecommerceRevenue: 215000000, serviceRevenue: 245000000 }
        ],

        // Doanh thu chi tiết theo ngành hàng
        analyticsRevenueCommerce: [
            { category: 'Thức ăn hạt khô', revenue: 145000000, share: 42, growth: '+18.5%' },
            { category: 'Pate & Treats dinh dưỡng', revenue: 68000000, share: 20, growth: '+24.2%' },
            { category: 'Thuốc & Y tế đặc trị', revenue: 55000000, share: 16, growth: '+12.0%' },
            { category: 'Vệ sinh & Cát đậu nành', revenue: 42000000, share: 12, growth: '+8.4%' },
            { category: 'Phụ kiện & Balo đồ chơi', revenue: 35000000, share: 10, growth: '+15.1%' }
        ],
        analyticsRevenueService: [
            { category: 'Spa & Cắt tỉa Grooming', revenue: 168000000, share: 45, growth: '+28.4%' },
            { category: 'Khám chữa bệnh & Nội trú', revenue: 95000000, share: 25, growth: '+14.2%' },
            { category: 'Khách sạn thú cưng Pet Hotel', revenue: 52000000, share: 14, growth: '+35.0%' },
            { category: 'Tiêm chủng & Phòng dịch', revenue: 38000000, share: 10, growth: '+9.8%' },
            { category: 'Cấp cứu 24/7 & Xe đưa đón', revenue: 22000000, share: 6, growth: '+19.6%' }
        ],

        // Giỏ hàng & Booking flow
        cart: [],
        bookingItem: null,
        prodModalQty: 1,

        // Form thêm thú cưng mới (Có hỗ trợ tải ảnh và xác thực đỏ)
        newPetData: {
            name: '',
            type: 'Chó',
            breed: '',
            gender: 'Đực',
            age: '',
            weight: '',
            avatar: '',
            appearance: '',
            allergies: '',
            diet: '',
            habits: '',
            personality: '',
            ownerName: 'Nguyễn Phương Thảo',
            ownerPhone: '0988 123 456',
            ownerAddress: 'Căn hộ 12.04 Tòa Park 6, Vinhomes Central Park, Bình Thạnh, TP.HCM',
            ownerEmergency: '0912 345 678 (Chồng)'
        },

        newProdForm: {
            sku: '',
            name: '',
            brand: '',
            price: null,
            stockQ1: 20,
            stockBT: 15,
            stockQ7: 25,
            category: 'Thức ăn & Dinh dưỡng',
            img: 'https://images.unsplash.com/photo-1589924691995-400dc9ecc119?auto=format&fit=crop&w=500&q=80',
            desc: ''
        },

        restockForm: {
            productId: '',
            branch: 'Q1',
            quantity: 50,
            costPrice: null,
            supplier: '',
            notes: ''
        },

        checkoutForm: {
            name: 'Nguyễn Hoàng Giang',
            phone: '0909123456',
            address: '125 Hoàng Quốc Việt, Cầu Giấy, Hà Nội',
            paymentMethod: 'momo'
        },
        momoQrImage: 'momo_qr.jpg',

        // Live Chat Box
        chatMessages: [
            {
                sender: 'bot',
                text: 'Xin chào quý khách! Bác sĩ thú y và Đội ngũ CSKH PetCare360 rất hân hạnh được đồng hành cùng bạn và bé cưng. Bạn đang cần hỗ trợ dịch vụ nào ạ?',
                time: 'Vừa xong'
            }
        ],
        newChatMessage: '',

        // COMPUTED & GETTERS
        get cartItemsCount() {
            return this.cart.reduce((sum, item) => sum + (item.qty || 1), 0);
        },

        get cartTotal() {
            return this.cart.reduce((sum, item) => sum + (item.price * (item.qty || 1)), 0);
        },

        // Lọc sản phẩm theo 3 danh mục chính xác
        get filteredProducts() {
            return this.products.filter(p => {
                const cat = this.filterCategory || 'all';
                const matchCat = (cat === 'all') || (p.category === cat);
                const query = (this.searchQuery || this.productSearchQuery || '').toLowerCase().trim();
                const matchSearch = !query || p.name.toLowerCase().includes(query) || (p.brand && p.brand.toLowerCase().includes(query));
                return matchCat && matchSearch;
            });
        },

        // Lọc dịch vụ theo 4 danh mục chính xác
        get filteredServices() {
            return this.services.filter(s => {
                const cat = this.filterServiceCategory || 'all';
                const matchCat = (cat === 'all') || (s.category === cat);
                const query = (this.serviceSearchQuery || this.searchQuery || '').toLowerCase().trim();
                const matchSearch = !query || s.name.toLowerCase().includes(query) || (s.desc && s.desc.toLowerCase().includes(query));
                return matchCat && matchSearch;
            });
        },

        get filteredArticles() {
            return this.articles.filter(art => {
                const cat = (this.filterArticleCat || 'all');
                const matchCat = cat === 'all' || art.category.toLowerCase().includes(cat.toLowerCase());
                const query = (this.searchArticleQuery || this.searchQuery || '').toLowerCase();
                const matchSearch = !query || art.title.toLowerCase().includes(query) || art.summary.toLowerCase().includes(query);
                return matchCat && matchSearch;
            });
        },

        get filteredAppointments() {
            return this.appointments.filter(apt => {
                const q = (this.appointmentSearchQuery || '').toLowerCase();
                const matchQ = !q || apt.customerName.toLowerCase().includes(q) || apt.petName.toLowerCase().includes(q) || apt.id.toLowerCase().includes(q);
                const matchServ = (this.appointmentServiceFilter || 'all') === 'all' || apt.serviceName.includes(this.appointmentServiceFilter);
                const matchBranch = (this.globalBranch || 'all') === 'all' || apt.branch.includes(this.getBranchLabel(this.globalBranch));
                return matchQ && matchServ && matchBranch;
            });
        },

        get filteredAdminOrders() {
            return this.orders.filter(ord => {
                const q = (this.orderSearchQuery || '').toLowerCase();
                const matchQ = !q || ord.customer.toLowerCase().includes(q) || ord.id.toLowerCase().includes(q);
                const matchStatus = (this.orderStatusFilter || 'all') === 'all' || ord.status === this.orderStatusFilter;
                const matchBranch = (this.globalBranch || 'all') === 'all' || (ord.branch === this.globalBranch);
                return matchQ && matchStatus && matchBranch;
            });
        },

        get filteredOrdersByBranch() {
            return this.filteredAdminOrders;
        },

        get filteredProductsInventory() {
            return this.products.filter(p => {
                const q = (this.productSearchQuery || '').toLowerCase();
                const matchQ = !q || p.name.toLowerCase().includes(q) || p.sku.toLowerCase().includes(q);
                const totalStock = this.getSafeTotalStock(p);
                const matchLow = !this.showLowStockOnly || totalStock <= 10;
                return matchQ && matchLow;
            });
        },

        get filteredAdminPets() {
            return this.pets.filter(p => {
                const q = (this.petSearchQuery || '').toLowerCase();
                return !q || p.name.toLowerCase().includes(q) || p.breed.toLowerCase().includes(q) || (p.chipId && p.chipId.includes(q)) || (p.ownerName && p.ownerName.toLowerCase().includes(q));
            });
        },

        get filteredAdminCustomers() {
            return this.customers.filter(c => {
                const q = (this.customerSearchQuery || '').toLowerCase();
                return !q || c.name.toLowerCase().includes(q) || c.phone.includes(q) || c.email.toLowerCase().includes(q) || (c.pets && c.pets.toLowerCase().includes(q));
            });
        },

        // TÍNH TOÁN AN TOÀN TRÁNH NaN DOANH THU
        get unreadNotificationsCount() {
            return (this.adminNotifications || []).filter(n => !n.read).length;
        },

        get totalEcommerceRevenue() {
            const list = this.revenueMonthlyMock || [];
            return list.reduce((sum, item) => sum + (Number(item.ecommerceRevenue) || 0), 0);
        },

        get totalServiceRevenue() {
            const list = this.revenueMonthlyMock || [];
            return list.reduce((sum, item) => sum + (Number(item.serviceRevenue) || 0), 0);
        },

        get totalRevenueFiltered() {
            if (this.adminTimeFilter === 'today') return 18500000;
            if (this.adminTimeFilter === '7days') return 112000000;
            if (this.adminTimeFilter === 'month') return 460000000;
            if (this.adminTimeFilter === 'quarter') return 1380000000;
            return this.totalEcommerceRevenue + this.totalServiceRevenue;
        },

        get pendingOrdersCount() {
            return this.orders.filter(o => o.status !== 'Hoàn thành').length;
        },

        get inProgressAppointmentsCount() {
            return this.appointments.filter(a => a.status === 'Đang tiếp khách' || a.status === 'Đã đặt hẹn').length;
        },

        get lowStockCount() {
            return this.products.filter(p => this.getSafeTotalStock(p) <= 10).length;
        },

        get urgentTasksCount() {
            return this.pendingOrdersCount + this.inProgressAppointmentsCount;
        },

        // Helper tính tổng tồn kho an toàn tuyệt đối tránh NaN
        getSafeTotalStock(p) {
            const q1 = Number(p.stockQ1 !== undefined ? p.stockQ1 : (p.q1 !== undefined ? p.q1 : 0)) || 0;
            const bt = Number(p.stockBT !== undefined ? p.stockBT : (p.bt !== undefined ? p.bt : 0)) || 0;
            const q7 = Number(p.stockQ7 !== undefined ? p.stockQ7 : (p.q7 !== undefined ? p.q7 : 0)) || 0;
            return q1 + bt + q7;
        },

        // Helper label formatters
        formatCurrency(amount) {
            const num = Number(amount);
            if (isNaN(num) || (!num && num !== 0)) return '0 đ';
            return new Intl.NumberFormat('vi-VN', { style: 'currency', currency: 'VND' }).format(num);
        },

        formatMoney(amount) {
            return this.formatCurrency(amount);
        },

        getBranchLabel(code) {
            if (code === 'HN' || code === 'Q1') return 'Quận 1';
            if (code === 'Q7') return 'Quận 7';
            if (code === 'BT') return 'Bình Thạnh';
            return 'Toàn Hệ Thống';
        },

        getTimeFilterLabel(code) {
            if (code === 'today') return 'Hôm nay';
            if (code === '7days') return '7 ngày qua';
            if (code === 'month') return 'Tháng này';
            if (code === 'quarter') return 'Quý này';
            return 'Toàn bộ thời gian';
        },

        formatAppointmentStatus(status) {
            return status || 'Đã đặt hẹn';
        },

        formatOrderStatusLabel(status) {
            if (status === 'deposit_paid' || status === 'Đã cọc' || status === 'Đã cọc 50%') return 'Đã cọc 50%';
            if (status === 'PENDING' || status === 'pending') return 'Chờ xác nhận';
            if (status === 'PREPARING') return 'Đang xử lý';
            if (status === 'DELIVERING') return 'Đang giao hàng';
            if (status === 'COMPLETED') return 'Hoàn thành';
            if (status === 'CANCELLED') return 'Đã hủy';
            return status || 'Đã ghi nhận';
        },

        // Khởi tạo app & vẽ biểu đồ doanh thu Chart.js
        initApp() {
            console.log('PetCare360 Unified SuperApp Initialized!');
            if (this.customerProfile && (!this.customerProfile.pets || this.customerProfile.pets.length === 0)) {
                this.customerProfile.pets = this.pets;
            }
            if (this.serviceBookingForm && this.serviceBookingForm.petId) {
                this.syncPetBookingDetails(this.serviceBookingForm.petId);
            }
            if (window.lucide) {
                window.lucide.createIcons();
            }
            this.$nextTick(() => {
                this.renderRevenueChart();
            });
        },

        // VẼ BIỂU ĐỒ DOANH THU 6 THÁNG GẦN NHẤT BẰNG CHART.JS
        renderRevenueChart() {
            const canvas = document.getElementById('revenueChart');
            if (!canvas) return;

            // Xóa instance cũ nếu tồn tại
            if (window.petcareRevenueChartInstance) {
                window.petcareRevenueChartInstance.destroy();
                window.petcareRevenueChartInstance = null;
            }

            const data = this.revenueMonthlyMock || [];
            if (data.length === 0) return;

            const labels = data.map(d => d.month);
            // Quy đổi sang Triệu VNĐ: Math.round(revenue / 1000000)
            const ecomData = data.map(d => Math.round((Number(d.ecommerceRevenue) || 0) / 1000000));
            const servData = data.map(d => Math.round((Number(d.serviceRevenue) || 0) / 1000000));

            const ctx = canvas.getContext('2d');
            window.petcareRevenueChartInstance = new Chart(ctx, {
                type: 'bar',
                data: {
                    labels: labels,
                    datasets: [
                        {
                            label: 'Sản phẩm E-Commerce (Triệu VNĐ)',
                            data: ecomData,
                            backgroundColor: '#0d9488', // teal-600
                            borderColor: '#0f766e',
                            borderWidth: 1,
                            borderRadius: 6
                        },
                        {
                            label: 'Dịch vụ Spa & Hotel (Triệu VNĐ)',
                            data: servData,
                            backgroundColor: '#6366f1', // indigo-500
                            borderColor: '#4f46e5',
                            borderWidth: 1,
                            borderRadius: 6
                        }
                    ]
                },
                options: {
                    responsive: true,
                    maintainAspectRatio: false,
                    plugins: {
                        legend: {
                            position: 'top',
                            labels: {
                                boxWidth: 14,
                                font: { size: 12, weight: 'bold' }
                            }
                        },
                        tooltip: {
                            callbacks: {
                                label: function(context) {
                                    return context.dataset.label + ': ' + context.parsed.y + ' Triệu VNĐ';
                                }
                            }
                        }
                    },
                    scales: {
                        x: {
                            grid: { display: false },
                            ticks: { font: { size: 11, weight: 'bold' } }
                        },
                        y: {
                            beginAtZero: true,
                            title: {
                                display: true,
                                text: 'Doanh thu (Triệu VNĐ)',
                                font: { size: 11, weight: 'bold' }
                            },
                            ticks: {
                                callback: function(value) {
                                    return value + ' tr';
                                }
                            }
                        }
                    }
                }
            });
        },

        // Điều hướng & Auth
        openLoginModal() {
            this.loginUsername = '';
            this.loginPassword = '';
            this.loginError = '';
            this.showLoginModal = true;
            this.loginModalOpen = true;
        },

        handleLogin() {
            const user = (this.loginUsername || '').trim();
            const pass = (this.loginPassword || '').trim();

            if (!user || !pass) {
                this.loginError = 'Tên đăng nhập hoặc mật khẩu không đúng.';
                return;
            }

            if (user === 'teamnhonho' && pass === 'noletdtu$2006') {
                this.isLoggedIn = true;
                this.currentRole = 'admin';
                this.activeAdminTab = 'dashboard';
                this.showLoginModal = false;
                this.loginModalOpen = false;
                this.loginError = '';
                alert('Đăng nhập thành công với quyền Quản Trị Viên (Admin PetCare360)!');
                this.$nextTick(() => {
                    this.renderRevenueChart();
                });
            } else {
                this.isLoggedIn = true;
                this.currentRole = 'customer';
                this.showLoginModal = false;
                this.loginModalOpen = false;
                this.loginError = '';
                alert('Đăng nhập thành công tài khoản Khách Hàng: ' + user + '!');
            }
        },

        logout() {
            this.isLoggedIn = false;
            this.currentRole = 'customer';
            this.activeCustomerTab = 'home';
            alert('Bạn đã đăng xuất tài khoản thành công.');
        },

        handleLogout() {
            this.logout();
        },

        switchAdminTab(tab) {
            this.activeAdminTab = tab;
            if (tab === 'dashboard' || tab === 'analytics') {
                if (typeof this.$nextTick === 'function') {
                    this.$nextTick(() => {
                        this.renderAdminRevenueChart();
                    });
                } else {
                    this.renderAdminRevenueChart();
                }
            }
        },

        applyTimeFilter(period) {
            this.adminTimeFilter = period;
            alert('Đã cập nhật bộ lọc thời gian: ' + this.getTimeFilterLabel(period));
            this.$nextTick(() => {
                this.renderRevenueChart();
            });
        },

        // Quản lý thông báo Admin
        toggleAdminNotifications() {
            this.showAdminNotifications = !this.showAdminNotifications;
        },

        markNotificationRead(id) {
            const notif = (this.adminNotifications || []).find(n => n.id === id);
            if (notif) notif.read = true;
        },

        markAllNotificationsRead() {
            this.adminNotifications.forEach(n => n.read = true);
            alert('Đã đánh dấu đọc tất cả thông báo!');
        },

        // Modal triggers
        openProductDetail(product) {
            this.selectedProductModal = product;
            this.prodModalQty = 1;
        },

        openServiceDetail(service) {
            this.selectedServiceModal = service;
        },

        openArticleDetail(article) {
            this.selectedArticle = article;
            this.selectedArticleModal = article;
        },

        openPetHealthModal(pet) {
            this.selectedPetHealthModal = pet;
        },

        openPolicyModal(type) {
            this.showLegalModal = true;
            this.policyModalOpen = true;
        },

        openAddProductModal() {
            this.showAddProductModal = true;
            this.addProductModalOpen = true;
        },

        openRestockModal(product) {
            this.showRestockModal = true;
            this.restockModalOpen = true;
            if (product) {
                this.restockForm.productId = product.id;
            }
        },

        openCustomerSupportChat() {
            this.showChatModal = true;
            this.chatModalOpen = true;
        },

        openChatWithCustomer(customerName) {
            this.showChatModal = true;
            this.chatModalOpen = true;
        },

        openNewAppointmentModal() {
            alert('Để tạo lịch hẹn mới cho khách, vui lòng chọn dịch vụ trong danh mục Dịch Vụ.');
            this.activeCustomerTab = 'booking';
        },

        openOrderDetail(order) {
            this.selectedOrder = order;
            this.orderDrawerOpen = true;
        },

        // Thao tác giỏ hàng & Đặt lịch
        addToCart(product, qty = 1) {
            const existing = this.cart.find(item => item.id === product.id && !item.isService);
            const validImg = product.image || product.img || this.getItemImage(product);
            if (existing) {
                existing.qty += qty;
                existing.quantity = existing.qty;
                if (!existing.image) existing.image = validImg;
                if (!existing.img) existing.img = validImg;
            } else {
                this.cart.push({
                    id: product.id,
                    name: product.name,
                    price: product.price,
                    img: validImg,
                    image: validImg,
                    qty: qty,
                    quantity: qty,
                    isService: false
                });
            }
            this.showCartDrawer = true;
            this.cartOpen = true;
        },

        buyNow(product, qty = 1) {
            this.addToCart(product, qty);
        },

        removeFromCart(index) {
            this.cart.splice(index, 1);
        },

        openBookingModalForService(service) {
            let cartService = this.cart.find(i => i.id === service.id && i.isService);
            if (!cartService) {
                const sImg = service.image || service.img || this.getItemImage(service);
                cartService = {
                    id: service.id,
                    name: service.name,
                    price: service.price,
                    img: sImg,
                    image: sImg,
                    qty: 1,
                    quantity: 1,
                    isService: true,
                    selectedPet: this.pets.length > 0 ? this.pets[0].name : '',
                    bookingDate: new Date(Date.now() + 86400000).toISOString().split('T')[0],
                    bookingTime: '09:30',
                    bookingBranch: 'Chi nhánh Quận 7 (450 Nguyễn Thị Thập, P. Tân Quy, Q7, TP.HCM)',
                    bookingNotes: ''
                };
                this.cart.push(cartService);
            }
            this.bookingItem = cartService;
            this.showBookingDetailModal = true;
            this.bookingDetailModalOpen = true;
        },

        saveBookingDetails() {
            if (!this.bookingItem.selectedPet || !this.bookingItem.bookingDate) {
                alert('Vui lòng chọn thú cưng và ngày hẹn!');
                return;
            }
            this.showBookingDetailModal = false;
            this.bookingDetailModalOpen = false;
            this.showCartDrawer = true;
            this.cartOpen = true;
            alert('Đã cập nhật thông tin đặt lịch chi tiết cho bé ' + this.bookingItem.selectedPet + ' thành công!');
        },

        // VALIDATION: Bắt buộc điền đủ đặt lịch chi tiết cho dịch vụ trước khi thanh toán
        checkAndOpenCheckout() {
            if (this.cart.length === 0) {
                alert('Giỏ hàng của bạn đang trống! Vui lòng chọn sản phẩm hoặc dịch vụ.');
                return;
            }

            const incompleteService = this.cart.find(item => item.isService && (!item.bookingDate || !item.selectedPet) && (!item.bookingDetails || !item.bookingDetails.date));
            if (incompleteService) {
                alert('⚠️ NHẮC NHỞ: Bạn chưa điền đầy đủ thông tin "Đặt lịch chi tiết" (chọn thú cưng và ngày hẹn) cho dịch vụ: "' + incompleteService.name + '". Vui lòng hoàn tất thông tin trước khi thanh toán!');
                this.openBookingModalForService(incompleteService);
                return;
            }

            if (!this.checkoutForm.name || this.checkoutForm.name === 'Nguyễn Phương Thảo') {
                this.checkoutForm.name = this.checkoutShippingForm.name || (this.customerProfile ? this.customerProfile.name : 'Nguyễn Hoàng Giang');
                this.checkoutForm.phone = this.checkoutShippingForm.phone || (this.customerProfile ? this.customerProfile.phone : '0909123456');
                this.checkoutForm.address = this.checkoutShippingForm.address ? (this.checkoutShippingForm.address + ', ' + this.checkoutShippingForm.ward + ', ' + this.checkoutShippingForm.district + ', ' + this.checkoutShippingForm.city) : ((this.customerProfile ? this.customerProfile.address : '') || '125 Hoàng Quốc Việt, Cầu Giấy, Hà Nội');
            }
            if (!this.checkoutForm.paymentMethod) {
                this.checkoutForm.paymentMethod = 'momo';
            }
            if (!this.checkoutForm.orderCode) {
                this.checkoutForm.orderCode = 'DH' + Math.floor(100000 + Math.random() * 900000);
            }

            // Đồng bộ thông tin người nhận sang form nhận hàng & thanh toán
            if (!this.checkoutShippingForm.name || this.checkoutShippingForm.name === 'Nguyễn Phương Thảo') {
                this.checkoutShippingForm.name = (this.customerProfile ? this.customerProfile.name : '') || 'Nguyễn Hoàng Giang';
                this.checkoutShippingForm.phone = (this.customerProfile ? this.customerProfile.phone : '') || '0909123456';
                this.checkoutShippingForm.address = (this.customerProfile ? this.customerProfile.address : '') || '125 Hoàng Quốc Việt';
            }

            // Đóng sidebar giỏ hàng và chuyển thẳng sang màn hình "2. Thông tin nhận hàng & Lịch hẹn" (bỏ qua modal Xác nhận đơn hàng & Dịch Vụ)
            this.showCartDrawer = false;
            this.cartOpen = false;
            this.showCheckoutModal = false;
            this.activeCustomerTab = 'cart';
            this.cartStep = 2;
            window.scrollTo({ top: 0, behavior: 'smooth' });
        },
        // HÀM TIỆN ÍCH LẤY ẢNH CHUẨN XÁC CHO SẢN PHẨM & DỊCH VỤ (FIX LỖI HIỂN THỊ ẢNH)
        getItemImage(item) {
            if (!item) return 'https://images.unsplash.com/photo-1543466835-00a7907e9de1?auto=format&fit=crop&w=300&q=80';
            if (item.image && typeof item.image === 'string' && item.image.trim() !== '') return item.image;
            if (item.img && typeof item.img === 'string' && item.img.trim() !== '') return item.img;
            
            // Tìm theo danh mục sản phẩm nếu có id hoặc tên
            if (this.products && this.products.length > 0) {
                const p = this.products.find(prod => (item.id && prod.id === item.id) || (item.name && (prod.name === item.name || item.name.includes(prod.name) || prod.name.includes(item.name))));
                if (p && (p.image || p.img)) return p.image || p.img;
            }
            
            // Map theo từ khóa tên sản phẩm / dịch vụ
            const n = (item.name || '').toLowerCase();
            if (n.includes('hotel') || n.includes('khách sạn') || n.includes('lưu trú')) {
                return 'https://images.unsplash.com/photo-1548199973-03cce0bbc87b?auto=format&fit=crop&w=400&q=80';
            }
            if (n.includes('grooming') || n.includes('spa') || n.includes('tắm') || n.includes('cắt tỉa') || n.includes('shave')) {
                return 'https://images.unsplash.com/photo-1516734212186-a967f81ad0d7?auto=format&fit=crop&w=400&q=80';
            }
            if (n.includes('tiêm') || n.includes('vắc-xin') || n.includes('khám') || n.includes('bác sĩ') || n.includes('xét nghiệm')) {
                return 'https://images.unsplash.com/photo-1576201836106-db1758fd1c97?auto=format&fit=crop&w=400&q=80';
            }
            if (n.includes('nexgard') || n.includes('ve rận') || n.includes('tẩy giun')) {
                return 'https://images.unsplash.com/photo-1576201836106-db1758fd1c97?auto=format&fit=crop&w=400&q=80';
            }
            if (n.includes('cat tree') || n.includes('trụ cào') || n.includes('cào móng')) {
                return 'https://images.unsplash.com/photo-1545249390-6bdfa286032f?auto=format&fit=crop&w=400&q=80';
            }
            if (n.includes('balo') || n.includes('phi thuyền') || n.includes('vận chuyển')) {
                return 'https://images.unsplash.com/photo-1522276498395-f4e0795392e6?auto=format&fit=crop&w=400&q=80';
            }
            if (n.includes('pate') || n.includes('churu') || n.includes('ciao') || n.includes('monge')) {
                return 'https://images.unsplash.com/photo-1533738363-b7f9aef128ce?auto=format&fit=crop&w=400&q=80';
            }
            if (n.includes('hạt') || n.includes('royal canin') || n.includes('orijen') || n.includes('thức ăn')) {
                return 'https://images.unsplash.com/photo-1589924691995-400dc9ecc119?auto=format&fit=crop&w=400&q=80';
            }
            if (n.includes('cát') || n.includes('tofu') || n.includes('cature')) {
                return 'https://images.unsplash.com/photo-1518791841217-8f162f1e1131?auto=format&fit=crop&w=400&q=80';
            }
            if (n.includes('gel') || n.includes('nutri')) {
                return 'https://images.unsplash.com/photo-1583337130417-3346a1be7dee?auto=format&fit=crop&w=400&q=80';
            }
            if (n.includes('sữa tắm') || n.includes('davis')) {
                return 'https://images.unsplash.com/photo-1584308666744-24d5c474f2ae?auto=format&fit=crop&w=400&q=80';
            }
            return 'https://images.unsplash.com/photo-1543466835-00a7907e9de1?auto=format&fit=crop&w=300&q=80';
        },


        confirmOrderAndPay() {
            if (!this.isModalCheckoutValid) {
                alert('⚠️ Vui lòng điền đầy đủ Họ tên, Số điện thoại hợp lệ (10 số VN) và Địa chỉ nhận hàng!');
                return;
            }

            // Khóa tạm tồn kho cho sản phẩm
            this.holdStockForCart();

            let paymentType = 'product_only';
            if (this.hasProduct && this.hasService) {
                paymentType = 'mixed_cart';
            } else if (this.hasHotel) {
                paymentType = 'hotel_deposit';
            } else if (this.hasOtherService) {
                paymentType = 'service_full';
            }

            const newOrderCode = this.checkoutForm.orderCode ? ('#' + this.checkoutForm.orderCode.replace('#', '')) : ('#' + Math.floor(100000 + Math.random() * 900000));
            const newOrderId = 'ORD-' + Math.floor(1000 + Math.random() * 9000);
            const todayStr = new Date().toLocaleDateString('vi-VN');

            const order = {
                id: newOrderId,
                orderCode: newOrderCode,
                date: todayStr,
                status: 'PENDING_PAYMENT',
                statusText: 'Chờ thanh toán (Giữ chỗ 15p)',
                badgeColor: 'bg-amber-100 text-amber-800 border-amber-200',
                payment_type: paymentType,
                has_mixed_cart: this.hasProduct && this.hasService,
                amount_paid: this.currentPayment,
                balance_due: this.remainingBalance,
                total: this.grandTotal,
                grandTotal: this.grandTotal,
                currentPayment: this.currentPayment,
                remainingBalance: this.remainingBalance,
                subtotal: this.cartSubtotal,
                totalProduct: this.totalProduct,
                totalOtherService: this.totalOtherService,
                totalHotel: this.totalHotel,
                hotelDeposit: this.hotelDeposit,
                shippingFee: this.effectiveShippingFee,
                shippingDiscount: this.shippingDiscount,
                orderDiscount: this.orderDiscount,
                totalDiscount: this.totalDiscount,
                paymentMethod: this.checkoutForm.paymentMethod,
                paymentMethodLabel: this.checkoutForm.paymentMethod === 'momo' ? 'Ví điện tử MoMo' : (this.checkoutForm.paymentMethod === 'vietqr' ? 'Chuyển khoản VietQR MB Bank' : 'Thanh toán COD'),
                paymentStatus: 'unpaid',
                pet_ship_address: this.hasPetShip ? ((this.petShipAddress.street || '') + ', ' + (this.petShipAddress.ward || '') + ', ' + (this.petShipAddress.district || '') + ', TP. Hồ Chí Minh') : null,
                recipient: {
                    name: this.checkoutForm.name,
                    phone: this.checkoutForm.phone,
                    address: this.checkoutForm.address
                },
                items: this.cart.map(i => ({ ...i, img: i.img || i.image || this.getItemImage(i), image: i.image || i.img || this.getItemImage(i) })),
                holdStockExpiresAt: Date.now() + 15 * 60 * 1000
            };

            this.completedOrderNumber = newOrderCode;
            this.completedOrderDate = todayStr;
            this.currentPendingOrder = order;
            this.customerOrdersEnhanced.unshift(order);
            this.orders.unshift(order);

            // Đồng bộ sang Admin Lịch hẹn nếu có dịch vụ
            const serviceItems = this.cart.filter(item => item.isService);
            serviceItems.forEach(serv => {
                this.appointments.unshift({
                    id: 'APT-' + Math.floor(1000 + Math.random() * 9000),
                    customerName: this.checkoutBookingContactName || this.checkoutShippingForm.name || this.customerProfile.name,
                    customerPhone: this.checkoutBookingContactPhone || this.checkoutShippingForm.phone || this.customerProfile.phone,
                    petship_address: this.hasPetShip ? (this.checkoutPetShipAddress.street + ', ' + this.checkoutPetShipAddress.ward + ', ' + this.checkoutPetShipAddress.district + ', TP. Hồ Chí Minh') : null,
                    payment_method: this.paymentMethod,
                    petName: serv.selectedPet || 'Bé cưng',
                    petType: 'Thú cưng khách chọn',
                    serviceName: serv.name,
                    date: serv.bookingDate || (serv.bookingDetails ? serv.bookingDetails.date : todayStr),
                    time: serv.bookingTime || (serv.bookingDetails ? serv.bookingDetails.slot : '09:00'),
                    branch: 'Cơ sở Chính: 88 Nguyễn Thị Minh Khai, Q1, TPHCM',
                    status: 'Đã đặt hẹn',
                    notes: (this.servicePetShipAddress ? ('PetShip đón tại: ' + this.servicePetShipAddress) : 'Khách tự đưa đón tại cơ sở 88 NTMK')
                });
            });

            const earnedPoints = Math.floor(this.currentPayment / 10000);
            if (this.customerProfile) {
                this.customerProfile.points = (this.customerProfile.points || 0) + earnedPoints;
            }

            this.startOrderCountdown();
            this.webhookSuccessReceived = false;
            this.uploadedReceiptUrl = null;

            this.showCheckoutModal = false;
            this.cart = [];
            this.activeCustomerTab = 'cart';
            this.cartStep = 4;
            window.scrollTo({ top: 0, behavior: 'smooth' });
        },

        // XỬ LÝ TẢI ẢNH THÚ CƯNG TỪ THIẾT BỊ (FILEREADER)
        handlePetPhotoUpload(event) {
            const file = event.target.files && event.target.files[0];
            if (file) {
                const reader = new FileReader();
                reader.onload = (e) => {
                    this.newPetData.avatar = e.target.result;
                    this.petFormError = '';
                };
                reader.readAsDataURL(file);
            }
        },

        // LƯU HỒ SƠ THÚ CƯNG MỚI (KIỂM TRA CẢNH BÁO ĐỎ NẾU CHƯA ĐỦ THÔNG TIN HOẶC CHƯA TẢI ẢNH)
        saveNewPet() {
            // Kiểm tra bắt buộc: Phải có ảnh thú cưng, tên, loài, giống, cân nặng
            if (!this.newPetData.avatar || !this.newPetData.avatar.trim()) {
                this.petFormError = '⚠️ Vui lòng tải ảnh thú cưng lên để hoàn tất nhận diện bé cưng!';
                return;
            }

            if (!this.newPetData.name || !this.newPetData.name.trim() || !this.newPetData.breed || !this.newPetData.weight) {
                this.petFormError = '⚠️ Vui lòng điền đầy đủ các thông tin bắt buộc (Tên bé, loài, giống loài, cân nặng)!';
                return;
            }

            this.petFormError = '';
            const newId = this.pets.length + 1;
            const newPet = {
                id: newId,
                name: this.newPetData.name.trim(),
                type: this.newPetData.type || 'Chó',
                species: this.newPetData.type || 'Chó',
                breed: this.newPetData.breed.trim() || 'Chưa cập nhật',
                gender: this.newPetData.gender || 'Đực',
                age: this.newPetData.age.trim() || 'Mới nhận nuôi',
                weight: String(this.newPetData.weight).trim(),
                chipId: '900118000' + Math.floor(100000 + Math.random() * 900000),
                chip: '900118000' + Math.floor(100000 + Math.random() * 900000),
                avatar: this.newPetData.avatar,
                image: this.newPetData.avatar,
                appearance: this.newPetData.appearance.trim() || 'Ngoại hình khỏe mạnh, đặc điểm nhận dạng đặc trưng',
                health: 'Đã hoàn tất kiểm tra lâm sàng ban đầu',
                allergies: this.newPetData.allergies.trim() || 'Không ghi nhận tiền sử dị ứng thuốc hay thực phẩm',
                diet: this.newPetData.diet.trim() || 'Thức ăn hạt dinh dưỡng theo độ tuổi, nước uống sạch đầy đủ',
                habits: this.newPetData.habits.trim() || 'Thích vui chơi, thói quen sinh hoạt ổn định',
                personality: this.newPetData.personality.trim() || 'Thân thiện, nghe lời chủ nuôi',
                ownerName: this.newPetData.ownerName.trim() || this.customerProfile.name,
                ownerPhone: this.newPetData.ownerPhone.trim() || this.customerProfile.phone,
                ownerAddress: this.newPetData.ownerAddress.trim() || this.customerProfile.address,
                ownerEmergency: this.newPetData.ownerEmergency.trim() || '1900 6868 (Hotline Cấp cứu)',
                isDefault: false,
                lastVaccine: 'Khám lâm sàng ban đầu (' + new Date().toLocaleDateString('vi-VN') + ')',
                nextVaccine: 'Nhắc lại sau 1 tháng',
                vaccines: [
                    { name: 'Khám lâm sàng ban đầu & Sổ tiêm', date: new Date().toLocaleDateString('vi-VN'), doctor: 'ThS.BS Nguyễn Minh Quân', nextDate: 'Hẹn 1 tháng sau', status: 'Đã hoàn thành' }
                ],
                medicalHistory: [
                    { date: new Date().toLocaleDateString('vi-VN'), diagnosis: 'Tạo hồ sơ thú cưng mới trên hệ thống PetCare360', treatment: 'Khám sàng lọc và tư vấn dinh dưỡng ban đầu', notes: 'Bé ngoan, thể trạng ổn định.' }
                ]
            };

            this.pets.push(newPet);
            this.customerProfile.petCount = this.pets.length;
            this.showAddPetModal = false;
            this.addPetModalOpen = false;

            // Reset form
            this.newPetData = {
                name: '',
                type: 'Chó',
                breed: '',
                gender: 'Đực',
                age: '',
                weight: '',
                avatar: '',
                appearance: '',
                allergies: '',
                diet: '',
                habits: '',
                personality: '',
                ownerName: this.customerProfile.name,
                ownerPhone: this.customerProfile.phone,
                ownerAddress: this.customerProfile.address,
                ownerEmergency: '0912 345 678'
            };

            alert('🎉 ĐÃ LƯU HỒ SƠ BÉ CƯNG! Hồ sơ bé ' + newPet.name + ' cùng ảnh chụp đã được hệ thống lưu trữ vĩnh viễn và đồng bộ sang dữ liệu Microchip toàn quốc.');
        },

        deletePet(id) {
            if (confirm('Bạn có chắc muốn xóa hồ sơ thú cưng này không?')) {
                this.pets = this.pets.filter(p => p.id !== id);
                this.customerProfile.petCount = this.pets.length;
                alert('Đã xóa hồ sơ bé thành công.');
            }
        },

        setDefaultPet(id) {
            this.pets.forEach(p => p.isDefault = (p.id === id));
            alert('Đã đặt làm bé cưng mặc định cho các dịch vụ tiếp theo.');
        },

        saveUserProfile() {
            this.showEditProfileModal = false;
            this.editProfileModalOpen = false;
            alert('Thông tin tài khoản và Avatar đại diện của bạn đã được cập nhật thành công!');
        },

        deleteAddress(id) {
            this.addresses = this.addresses.filter(a => a.id !== id);
            alert('Đã xóa địa chỉ thành công.');
        },

        setDefaultAddress(id) {
            this.addresses.forEach(a => a.isDefault = (a.id === id));
            alert('Đã đổi địa chỉ mặc định thành công.');
        },

        // Admin actions
        updateAppointmentStatusDirect(apt, status) {
            apt.status = status;
            alert('Đã cập nhật trạng thái lịch hẹn ' + apt.id + ' sang: "' + status + '"');
        },

        updateOrderStatus(order, status) {
            order.status = status;
            alert('Đã cập nhật trạng thái đơn hàng ' + order.id + ' sang: "' + status + '"');
        },

        adminSaveNewProduct() {
            if (!this.newProdForm.name || !this.newProdForm.price) {
                alert('Vui lòng điền đầy đủ tên sản phẩm và giá bán!');
                return;
            }
            const q1 = Number(this.newProdForm.stockQ1) || 20;
            const bt = Number(this.newProdForm.stockBT) || 15;
            const q7 = Number(this.newProdForm.stockQ7) || 25;
            this.products.unshift({
                id: this.products.length + 1,
                sku: this.newProdForm.sku || 'SKU-' + Math.floor(1000 + Math.random() * 9000),
                name: this.newProdForm.name,
                brand: this.newProdForm.brand || 'PetCare Brand',
                price: parseInt(this.newProdForm.price),
                rating: 5.0,
                reviews: 1,
                reviewsCount: 1,
                sold: 0,
                stockQ1: q1,
                stockBT: bt,
                stockQ7: q7,
                q1: q1, bt: bt, q7: q7,
                category: this.newProdForm.category || 'Thức ăn & Dinh dưỡng',
                categoryAdmin: this.newProdForm.category || 'Thức ăn & Dinh dưỡng',
                img: this.newProdForm.img || 'https://images.unsplash.com/photo-1589924691995-400dc9ecc119?auto=format&fit=crop&w=500&q=80',
                image: this.newProdForm.img || 'https://images.unsplash.com/photo-1589924691995-400dc9ecc119?auto=format&fit=crop&w=500&q=80',
                desc: this.newProdForm.desc || 'Sản phẩm mới nhập kho chính hãng.',
                description: this.newProdForm.desc || 'Sản phẩm mới nhập kho chính hãng.',
                ingredients: 'Nguyên liệu đạt tiêu chuẩn kiểm nghiệm an toàn thú y quốc tế.',
                usage: 'Sử dụng theo hướng dẫn chi tiết in trên bao bì sản phẩm.'
            });
            this.showAddProductModal = false;
            this.addProductModalOpen = false;
            alert('Đã thêm sản phẩm "' + this.newProdForm.name + '" vào kho hệ thống!');
        },

        adminSaveRestock() {
            if (!this.restockForm.productId) {
                alert('Vui lòng chọn sản phẩm cần nhập thêm!');
                return;
            }
            const prod = this.products.find(p => p.id == this.restockForm.productId);
            if (prod) {
                const addQty = parseInt(this.restockForm.quantity) || 50;
                if (this.restockForm.branch === 'Q1' || this.restockForm.branch === 'HN') {
                    prod.stockQ1 = (Number(prod.stockQ1 || prod.q1) || 0) + addQty;
                    prod.q1 = prod.stockQ1;
                } else if (this.restockForm.branch === 'Q7') {
                    prod.stockQ7 = (Number(prod.stockQ7 || prod.q7) || 0) + addQty;
                    prod.q7 = prod.stockQ7;
                } else {
                    prod.stockBT = (Number(prod.stockBT || prod.bt) || 0) + addQty;
                    prod.bt = prod.stockBT;
                }

                this.showRestockModal = false;
                this.restockModalOpen = false;
                alert('Đã nhập thêm ' + addQty + ' sản phẩm "' + prod.name + '" vào chi nhánh thành công! Tổng tồn kho mới: ' + this.getSafeTotalStock(prod));
            }
        },

        // Chat CSKH
        sendChatMessage() {
            const text = (this.newChatMessage || '').trim();
            if (!text) return;

            this.chatMessages.push({
                sender: 'user',
                text: text,
                time: new Date().toLocaleTimeString('vi-VN', { hour: '2-digit', minute: '2-digit' })
            });
            this.newChatMessage = '';

            setTimeout(() => {
                const box = document.getElementById('chat-messages-box');
                if (box) box.scrollTop = box.scrollHeight;
            }, 50);

            setTimeout(() => {
                let reply = 'Cảm ơn quý khách đã liên hệ! Bác sĩ thú y trực ban đã ghi nhận tình trạng của bé và sẽ phản hồi chi tiết trong ít phút.';
                const lower = text.toLowerCase();
                if (lower.includes('tiêm') || lower.includes('vắc xin') || lower.includes('vaccine')) {
                    reply = 'Dạ về lịch tiêm phòng, PetCare360 hiện có sẵn đầy đủ vắc-xin 7 bệnh chó và 4 bệnh mèo nhập khẩu từ Pháp và Mỹ. Bác sĩ luôn khám sàng lọc miễn phí trước khi tiêm. Bạn có thể đặt lịch ngay trong mục Dịch Vụ nhé!';
                } else if (lower.includes('spa') || lower.includes('tắm') || lower.includes('tỉa')) {
                    reply = 'Dạ gói Spa Cắt Tỉa Lông chuẩn 5 bước tại PetCare360 đang có ưu đãi tặng sấy ion âm dưỡng lông và vệ sinh tai móng trọn gói. Bạn muốn đặt lịch cho bé vào ngày nào ạ?';
                } else if (lower.includes('cấp cứu') || lower.includes('khẩn cấp') || lower.includes('ngộ độc')) {
                    reply = '🚨 BÁC SĨ CẤP CỨU ĐANG KẾT NỐI: Vui lòng giữ bình tĩnh, đặt bé nằm nghiêng nơi thoáng mát. Đội xe cấp cứu PetCare360 có thể đón bé ngay qua hotline khẩn cấp 1900 6868!';
                }

                this.chatMessages.push({
                    sender: 'bot',
                    text: reply,
                    time: new Date().toLocaleTimeString('vi-VN', { hour: '2-digit', minute: '2-digit' })
                });

                setTimeout(() => {
                    const box = document.getElementById('chat-messages-box');
                    if (box) box.scrollTop = box.scrollHeight;
                }, 50);
            }, 600);
        },

        sendQuickChat(promptText) {
            this.newChatMessage = promptText;
            this.sendChatMessage();
        },

        setOrderTypeFilter(type) {
            this.currentOrderTypeTab = type;
        },

        showToast(msg) {
            if (!this.toastNotification) {
                this.toastNotification = { show: false, message: '' };
            }
            this.toastNotification.message = msg;
            this.toastNotification.show = true;
            if (this._toastTimer) clearTimeout(this._toastTimer);
            this._toastTimer = setTimeout(() => {
                if (this.toastNotification) this.toastNotification.show = false;
            }, 2800);
            console.log('[PetCare360 Toast]:', msg);
        },

        toggleDarkMode() {
            // Deprecated as per user request
        },

        refreshChart() {
            alert('Đã cập nhật số liệu biểu đồ phân tích thời gian thực!');
            this.renderRevenueChart();
        },

        
        // ==================== METHOD HELPERS MỚI ====================
        
        // 1. SẢN PHẨM DETAIL HELPERS
        selectProductForDetail(prod) {
            this.selectedProductDetailId = prod.id;
            this.mainProductImage = prod.image || prod.img;
            this.productDetailQty = 1;
            this.activeCustomerTab = 'shop';
            window.scrollTo({ top: 0, behavior: 'smooth' });
        },

        get currentProductDetail() {
            return this.products.find(p => p.id === this.selectedProductDetailId) || this.products[0];
        },

        get currentProductDetailPrice() {
            return this.currentPrice;
        },

        // PDP VARIANT & PRICING ENGINE
        get selectedVariant() {
            const prod = this.currentProductDetail;
            if (prod && prod.variantConfig && prod.variantConfig.weights && prod.variantConfig.weights.length > 0) {
                const found = prod.variantConfig.weights.find(w => w.label === this.selectedWeight);
                if (found) return found;
                return prod.variantConfig.weights[0];
            }
            return { label: 'Tiêu chuẩn', price: (prod ? prod.price : 395000) };
        },

        get currentPrice() {
            return this.selectedVariant ? this.selectedVariant.price : (this.currentProductDetail?.price || 395000);
        },

        get currentProductDetailTotalPrice() {
            return this.currentPrice * (Number(this.productDetailQty) || 1);
        },

        selectProductWeight(w) {
            this.selectedWeight = w.label;
        },

        // CART ITEM QUANTITY ENGINE (Realtime update & badge reactivity)
        updateCartItemQuantity(id, variantLabel, newQty) {
            const item = this.cart.find(i => i.id === id || (i.productId === id && (i.variantLabel === variantLabel || i.variant === variantLabel)));
            if (!item) return;
            const targetQty = Number(newQty);
            if (targetQty <= 0) {
                if (confirm('Bạn có chắc muốn xóa sản phẩm "' + item.name + '" khỏi giỏ hàng?')) {
                    this.cart = this.cart.filter(i => i !== item);
                }
            } else {
                item.qty = targetQty;
                item.quantity = targetQty;
            }
        },

        // PDP CUSTOMER REVIEW & LIGHTBOX ACTIONS
        openProductReviewModal() {
            this.showCustomerReviewFormModal = true;
            this.newReviewRating = 5;
            this.hoverReviewRating = 0;
            this.newReviewText = '';
            this.newReviewMediaList = [];
        },

        handleReviewMediaUpload(e) {
            const files = e.target.files;
            if (!files || files.length === 0) return;
            for (let i = 0; i < files.length; i++) {
                const file = files[i];
                const reader = new FileReader();
                reader.onload = (event) => {
                    this.newReviewMediaList.push(event.target.result);
                };
                reader.readAsDataURL(file);
            }
        },

        removeReviewMedia(index) {
            this.newReviewMediaList.splice(index, 1);
        },

        submitCustomerReview() {
            if (this.newReviewRating === 0 || !this.newReviewText.trim()) return;
            const newRev = {
                id: Date.now(),
                author: this.customerProfile?.name || 'Nguyễn Phương Thảo',
                user: this.customerProfile?.name || 'Nguyễn Phương Thảo',
                avatar: this.customerProfile?.avatar || 'https://images.unsplash.com/photo-1534528741775-53994a69daeb?auto=format&fit=crop&w=300&q=80',
                rating: this.newReviewRating,
                stars: Array.from({ length: this.newReviewRating }, (_, i) => i + 1),
                date: 'Hôm nay',
                variant: this.currentProductDetail?.variantConfig ? (this.selectedWeight || '3kg') : 'Tiêu chuẩn',
                comment: this.newReviewText.trim(),
                photos: [...this.newReviewMediaList],
                photo: this.newReviewMediaList[0] || '',
                verified: true,
                likes: 0,
                isLiked: false,
                showReplyInput: false,
                newReplyText: '',
                replies: []
            };
            this.productReviewsList.unshift(newRev);
            this.showCustomerReviewFormModal = false;
            alert('🎉 Cảm ơn bạn đã gửi đánh giá sản phẩm thành công!');
        },

        openReviewPhotosLightbox() {
            const allPhotos = [];
            (this.productReviewsList || []).forEach(r => {
                if (r.photos && r.photos.length) {
                    r.photos.forEach(p => { if (p && !allPhotos.includes(p)) allPhotos.push(p); });
                } else if (r.photo && !allPhotos.includes(r.photo)) {
                    allPhotos.push(r.photo);
                }
            });
            if (allPhotos.length === 0) {
                allPhotos.push(this.mainProductImage || this.currentProductDetail?.image || 'https://images.unsplash.com/photo-1543466835-00a7907e9de1?auto=format&fit=crop&w=800&q=80');
            }
            this.reviewLightboxImages = allPhotos;
            this.reviewLightboxIndex = 0;
            this.showReviewLightboxModal = true;
        },

        openSingleReviewLightbox(photos, idx) {
            if (photos && photos.length) {
                this.reviewLightboxImages = photos;
                this.reviewLightboxIndex = idx || 0;
            } else {
                this.reviewLightboxImages = [this.mainProductImage];
                this.reviewLightboxIndex = 0;
            }
            this.showReviewLightboxModal = true;
        },

        reviewLightboxPrev() {
            if (!this.reviewLightboxImages.length) return;
            this.reviewLightboxIndex = (this.reviewLightboxIndex - 1 + this.reviewLightboxImages.length) % this.reviewLightboxImages.length;
        },

        reviewLightboxNext() {
            if (!this.reviewLightboxImages.length) return;
            this.reviewLightboxIndex = (this.reviewLightboxIndex + 1) % this.reviewLightboxImages.length;
        },

        toggleReviewLike(rev) {
            rev.isLiked = !rev.isLiked;
            rev.likes = (rev.likes || 0) + (rev.isLiked ? 1 : -1);
        },

        addReviewReply(rev) {
            if (!rev.newReplyText || !rev.newReplyText.trim()) return;
            if (!rev.replies) rev.replies = [];
            rev.replies.push({
                author: this.customerProfile?.name || 'Khách hàng',
                isAdmin: false,
                date: 'Vừa xong',
                content: rev.newReplyText.trim()
            });
            rev.newReplyText = '';
            rev.showReplyInput = false;
        },

        getRatingLabel(r) {
            const labels = { 1: 'Rất tệ (1 sao)', 2: 'Không hài lòng (2 sao)', 3: 'Bình thường (3 sao)', 4: 'Hài lòng (4 sao)', 5: 'Tuyệt vời (5 sao)' };
            return labels[r] || 'Chọn mức đánh giá';
        },

        // CHECKOUT STEP 2 BOOKING & PETSHIP VALIDATION GETTERS
        get hasPetShip() {
            if (this.checkoutPetShipMode === 'petship') return true;
            if (this.checkoutPetShipMode === 'facility') return false;
            return this.cart.some(it => it.isService && (it.needPetShip || (it.bookingDetails && it.bookingDetails.needPetShip) || (it.bookingDetails && it.bookingDetails.hasPetShip) || it.hasPetShip || it.usePetShip));
        },

        get petShipDistricts() {
            return (this.vnProvinces && this.vnProvinces[0] && this.vnProvinces[0].districts) ? this.vnProvinces[0].districts : [];
        },

        get petShipWards() {
            if (!this.petShipAddress || !this.petShipAddress.district) return [];
            const d = this.petShipDistricts.find(item => item.name === this.petShipAddress.district);
            return (d && d.wards) ? d.wards : [];
        },

        get isPetShipAddressValid() {
            if (!this.hasPetShip) return true;
            const addr = this.petShipAddress;
            if (!addr) return false;
            const street = (addr.street || '').trim();
            const district = (addr.district || '').trim();
            const ward = (addr.ward || '').trim();
            return street.length >= 5 && district.length > 0 && ward.length > 0;
        },

        get isCheckoutBookingFormValid() {
            if (!this.hasService) return true;
            const name = (this.checkoutBookingContactName || '').trim();
            const phone = (this.checkoutBookingContactPhone || '').trim().replace(/\s/g, '');
            const vnPhoneRegex = /^(0[35789])[0-9]{8}$/;
            if (name.length < 2) return false;
            if (!phone || !vnPhoneRegex.test(phone)) return false;
            if (this.hasPetShip && !this.isPetShipAddressValid) {
                return false;
            }
            return true;
        },

        get isStep2CheckoutValid() {
            if (this.hasProduct && !this.isCheckoutShippingFormValid) return false;
            if (this.hasService && !this.isCheckoutBookingFormValid) return false;
            if (this.hasPetShip && !this.isPetShipAddressValid) return false;
            return true;
        },


        get currentProductOriginalPrice() {
            return Math.round(this.currentProductDetailPrice * 1.25);
        },

        incProductQty() {
            this.productDetailQty++;
        },

        decProductQty() {
            if (this.productDetailQty > 1) this.productDetailQty--;
        },

        addProductDetailToCart() {
            const prod = this.currentProductDetail;
            const hasVariants = prod.variantConfig && prod.variantConfig.weights && prod.variantConfig.weights.length > 0;
            const variantLabel = hasVariants ? (this.selectedWeight + (this.selectedFlavor && prod.variantConfig.flavors ? (' - ' + (prod.variantConfig.flavors.find(f => f.id === this.selectedFlavor)?.label || this.selectedFlavor)) : '')) : 'Tiêu chuẩn';
            const unitPrice = this.currentPrice;
            const qty = Math.max(1, Number(this.productDetailQty) || 1);

            const item = {
                id: 'PD-' + prod.id + '-' + variantLabel.replace(/[\s\W]+/g, '_'),
                productId: prod.id,
                name: prod.name,
                variantLabel: variantLabel,
                variant: variantLabel,
                unitPrice: unitPrice,
                price: unitPrice,
                quantity: qty,
                qty: qty,
                img: this.mainProductImage || prod.image || prod.img,
                image: this.mainProductImage || prod.image || prod.img,
                isProduct: true,
                isService: false
            };
            const existing = this.cart.find(i => i.id === item.id);
            if (existing) {
                existing.qty += qty;
                existing.quantity = (existing.quantity || 0) + qty;
            } else {
                this.cart.push(item);
            }
            alert('🎉 Đã thêm ' + qty + ' sản phẩm "' + item.name + ' (' + item.variantLabel + ')" vào giỏ hàng!');
        },

        buyNowProductDetail() {
            this.addProductDetailToCart();
            this.activeCustomerTab = 'cart';
            this.cartStep = 2;
            window.scrollTo({ top: 0, behavior: 'smooth' });
        },

        // SHOP CATALOG METHODS & GETTERS
        openProductDetailPage(prod) {
            if (!prod) return;
            this.selectedProductDetailId = prod.id;
            this.mainProductImage = prod.image || prod.img;
            this.productThumbnails = [
                prod.image || prod.img,
                'https://images.unsplash.com/photo-1589924691995-400dc9ecc119?auto=format&fit=crop&w=400&q=80',
                'https://images.unsplash.com/photo-1568640347023-a616a30bc3bd?auto=format&fit=crop&w=400&q=80',
                'https://images.unsplash.com/photo-1548767797-d8c844163c4c?auto=format&fit=crop&w=400&q=80'
            ];
            this.shopViewMode = 'detail';
            window.scrollTo({ top: 0, behavior: 'smooth' });
        },

        // CAROUSEL NAVIGATION SCROLL METHODS
        scrollBestSellerLeft() {
            const el = document.getElementById('homepage-bestseller-carousel');
            if (el) el.scrollBy({ left: -320, behavior: 'smooth' });
        },
        scrollBestSellerRight() {
            const el = document.getElementById('homepage-bestseller-carousel');
            if (el) el.scrollBy({ left: 320, behavior: 'smooth' });
        },
        scrollSimilarLeft() {
            const el = document.getElementById('product-detail-similar-carousel');
            if (el) el.scrollBy({ left: -320, behavior: 'smooth' });
        },
        scrollSimilarRight() {
            const el = document.getElementById('product-detail-similar-carousel');
            if (el) el.scrollBy({ left: 320, behavior: 'smooth' });
        },

        // HELPER MAP GIÁ KHÁCH SẠN THEO CÂN NẶNG (ĐỐI CHIẾU CHÍNH XÁC 7 MỐC SIZE BẢNG GIÁ)
        getPetHotelPriceByWeight(weight) {
            const w = parseFloat(weight) || 5;
            if (w < 2) return 200000;
            if (w <= 5) return 250000;
            if (w <= 8) return 300000;
            if (w <= 12) return 350000;
            if (w <= 18) return 400000;
            if (w <= 25) return 450000;
            return 500000;
        },

        getPetHotelWeightLabel(weight) {
            const w = parseFloat(weight) || 5;
            if (w < 2) return 'Dưới 2kg';
            if (w <= 5) return '2kg - 5kg';
            if (w <= 8) return '5kg - 8kg';
            if (w <= 12) return '8kg - 12kg';
            if (w <= 18) return '12kg - 18kg';
            if (w <= 25) return '18kg - 25kg';
            return 'Trên 25kg';
        },

        getGroomingWeightTier(weight) {
            const w = parseFloat(weight) || 5;
            if (w < 2) return '< 2kg';
            if (w <= 5) return '2kg-5kg';
            if (w <= 8) return '5kg-8kg';
            if (w <= 12) return '8kg-12kg';
            if (w <= 18) return '12kg-18kg';
            if (w <= 25) return '18kg-25kg';
            if (w <= 35) return '25kg-35kg';
            return '> 35kg';
        },

        getHotelWeightTier(weight) {
            const w = parseFloat(weight) || 5;
            if (w < 2) return 'Dưới 2kg';
            if (w <= 5) return '2kg - 5kg';
            if (w <= 8) return '5kg - 8kg';
            if (w <= 12) return '8kg - 12kg';
            if (w <= 18) return '12kg - 18kg';
            if (w <= 25) return '18kg - 25kg';
            return 'Trên 25kg';
        },

        isGroomingCellSelected(weight, type) {
            if (this.currentPetGroomingTier !== weight) return false;
            if (type === 'spa') return this.groomingIncludeSpa;
            if (type === 'grooming') return this.groomingCutType === 'grooming';
            if (type === 'shave') return this.groomingCutType === 'shave';
            return false;
        },

        toggleGroomingSpa() {
            this.groomingIncludeSpa = !this.groomingIncludeSpa;
            // Bắt buộc chọn 1 nếu không chọn Spa
            if (!this.groomingIncludeSpa && (!this.groomingCutType || this.groomingCutType === 'none')) {
                this.groomingCutType = 'grooming';
            }
            this.recalcGroomingService();
        },

        setGroomingCutType(type) {
            if (type === 'none' && !this.groomingIncludeSpa) {
                this.groomingIncludeSpa = true;
            }
            this.groomingCutType = type;
            this.recalcGroomingService();
        },

        recalcGroomingService() {
            const row = this.groomingPriceList.find(r => r.weight === this.currentPetGroomingTier) || this.groomingPriceList[2];
            let price = 0;
            let labelParts = [];

            if (this.groomingIncludeSpa) {
                labelParts.push('Spa Tắm Sấy');
            }
            if (this.groomingCutType === 'grooming') {
                labelParts.push('Cắt Tỉa Lông (Grooming)');
            } else if (this.groomingCutType === 'shave') {
                labelParts.push('Cạo Lông (Shave)');
            }

            if (this.groomingIncludeSpa && this.groomingCutType === 'grooming') {
                price = row.grooming;
            } else if (this.groomingIncludeSpa && this.groomingCutType === 'shave') {
                price = row.shave;
            } else if (this.groomingIncludeSpa && (!this.groomingCutType || this.groomingCutType === 'none')) {
                price = row.spa;
            } else if (!this.groomingIncludeSpa && this.groomingCutType === 'grooming') {
                price = Math.max(150000, row.grooming - row.spa);
            } else if (!this.groomingIncludeSpa && this.groomingCutType === 'shave') {
                price = Math.max(120000, row.shave - row.spa);
            } else {
                price = row.spa;
            }

            this.baseServicePrice = price;
            this.selectedBaseService = {
                id: 'grooming_' + (this.groomingCutType || 'spa') + '_' + row.weight,
                name: 'Grooming & Spa: ' + labelParts.join(' + ') + ' (' + row.weight + ')',
                category: 'grooming',
                type: this.groomingCutType || 'spa',
                weightTier: row.weight,
                price: price,
                duration: (this.groomingIncludeSpa && this.groomingCutType && this.groomingCutType !== 'none') ? '90 - 120 phút' : '45 - 60 phút'
            };
            this.serviceBookingForm.serviceName = this.selectedBaseService.name;
        },

        selectGroomingCell(row, type) {
            this.currentPetGroomingTier = row.weight;
            this.selectedWeightSize = row.weight;
            if (type === 'spa') {
                this.toggleGroomingSpa();
            } else if (type === 'grooming') {
                if (this.groomingCutType === 'grooming' && this.groomingIncludeSpa) {
                    this.groomingCutType = 'none';
                } else {
                    this.groomingCutType = 'grooming';
                }
                this.recalcGroomingService();
            } else if (type === 'shave') {
                if (this.groomingCutType === 'shave' && this.groomingIncludeSpa) {
                    this.groomingCutType = 'none';
                } else {
                    this.groomingCutType = 'shave';
                }
                this.recalcGroomingService();
            }
            const bookingBox = document.getElementById('pet-service-booking-box');
            if (bookingBox) {
                bookingBox.scrollIntoView({ behavior: 'smooth' });
            }
        },

        selectHotelOption(plan, optionType) {
            const isOvernight = (optionType === 'overnight');
            const price = isOvernight ? plan.price : (plan.daycarePrice || Math.round(plan.price * 0.7));
            const duration = isOvernight ? 'Lưu trú theo ngày (24h)' : 'Bán trú trong ngày (09:00 - 19:00)';
            const label = isOvernight ? 'Lưu Trú Qua Đêm (24h)' : 'Bán Trú Daycare (09:00 - 19:00)';
            this.currentPetHotelTier = plan.size;
            this.selectedBaseService = {
                id: 'hotel_' + optionType + '_' + plan.size,
                name: 'Khách Sạn Thú Cưng 5 Sao (' + label + ' - Size ' + plan.size + ')',
                category: 'hotel',
                type: optionType,
                weightTier: plan.size,
                price: price,
                duration: duration
            };
            this.baseServicePrice = price;
            this.selectedWeightSize = plan.size;
            this.serviceBookingForm.serviceName = this.selectedBaseService.name;
            this.hotelPopupRow = null;
            const bookingBox = document.getElementById('pet-service-booking-box');
            if (bookingBox) {
                bookingBox.scrollIntoView({ behavior: 'smooth' });
            }
        },

        selectVaccineRow(vac) {
            this.selectedBaseService = {
                id: 'vaccine_' + vac.name,
                name: vac.name,
                category: 'vaccine',
                type: 'vaccine',
                weightTier: 'Tất cả kích thước',
                price: vac.price,
                duration: vac.duration || '30 phút'
            };
            this.baseServicePrice = vac.price;
            this.serviceBookingForm.serviceName = vac.name;
            const bookingBox = document.getElementById('pet-service-booking-box');
            if (bookingBox) {
                bookingBox.scrollIntoView({ behavior: 'smooth' });
            }
        },

        syncPetBookingDetails(petId) {
            const id = Number(petId);
            const pet = this.pets.find(p => p.id === id) || this.pets[0];
            if (pet) {
                this.serviceBookingForm.petId = pet.id;
                this.petBookingDetail.petId = pet.id;
                this.petBookingDetail.name = pet.name;
                this.petBookingDetail.species = pet.species || pet.type || 'Chó';
                this.petBookingDetail.breed = pet.breed || 'Corgi';
                this.petBookingDetail.weight = parseFloat(pet.weight) || 5;
                this.petBookingDetail.age = pet.age || '2 tuổi';
                this.petBookingDetail.gender = pet.gender || 'Đực';
                this.petBookingDetail.allergies = pet.allergies || 'Không dị ứng';
                this.petBookingDetail.diet = pet.diet || 'Ăn hạt tiêu chuẩn';
                this.petBookingDetail.vaccinePhoto = pet.avatar || pet.image;

                // Tự động map mốc cân nặng sang Grooming & Hotel
                const w = this.petBookingDetail.weight;
                this.currentPetGroomingTier = this.getGroomingWeightTier(w);
                this.currentPetHotelTier = this.getHotelWeightTier(w);
                this.selectedWeightSize = this.currentPetHotelTier;

                if (this.servicePricingTab === 'hotel') {
                    const hotelPrice = this.getPetHotelPriceByWeight(w);
                    this.baseServicePrice = hotelPrice;
                    this.selectedBaseService = {
                        id: 'hotel_overnight_' + this.currentPetHotelTier,
                        name: 'Khách Sạn Thú Cưng Tiêu Chuẩn 5 Sao (Lưu Trú Qua Đêm 24h - ' + this.currentPetHotelTier + ')',
                        category: 'hotel',
                        type: 'overnight',
                        weightTier: this.currentPetHotelTier,
                        price: hotelPrice,
                        duration: 'Lưu trú theo ngày (24h)'
                    };
                    this.serviceBookingForm.serviceName = this.selectedBaseService.name;
                } else if (this.servicePricingTab === 'grooming' || this.servicePricingTab === 'spa') {
                    this.recalcGroomingService();
                } else if (this.servicePricingTab === 'vaccine') {
                    if (!this.selectedBaseService || this.selectedBaseService.category !== 'vaccine') {
                        this.selectVaccineRow(this.vaccinePriceList[0]);
                    }
                }
            }
        },

        selectPetHotelWeightPlan(plan) {
            this.baseServicePrice = Number(plan.price) || 200000;
            this.selectedWeightSize = plan.size;
            this.serviceBookingForm.serviceName = 'Khách Sạn Thú Cưng Tiêu Chuẩn 5 Sao (' + plan.size + ')';
            const bookingBox = document.getElementById('pet-service-booking-box');
            if (bookingBox) {
                bookingBox.scrollIntoView({ behavior: 'smooth' });
            }
        },

        backToShopCatalog() {
            this.shopViewMode = 'catalog';
            window.scrollTo({ top: 0, behavior: 'smooth' });
        },

        resetShopFilters() {
            this.shopCategory = '';
            this.shopSpecies = '';
            this.shopProductType = '';
            this.shopBrand = '';
            this.shopMaxPrice = 1500000;
            this.shopExpressShip = false;
            this.shopSortBy = 'newest';
            this.searchQuery = '';
            this.shopCurrentPage = 1;
        },

        scrollToCatalogGrid() {
            const el = document.getElementById('shopCatalogSection');
            if (el) el.scrollIntoView({ behavior: 'smooth' });
        },

        get filteredCatalogProducts() {
            let list = [...this.products];
            if (this.shopCategory) {
                list = list.filter(p => p.category === this.shopCategory);
            }
            if (this.shopSpecies) {
                list = list.filter(p => p.species === this.shopSpecies || (this.shopSpecies === 'Thỏ' && (p.category.includes('Phụ kiện') || p.category.includes('Dinh dưỡng'))));
            }
            if (this.shopProductType) {
                list = list.filter(p => p.productType === this.shopProductType);
            }
            if (this.shopBrand) {
                list = list.filter(p => p.brandName === this.shopBrand || (p.brand && p.brand.toLowerCase().includes(this.shopBrand.toLowerCase())));
            }
            if (this.shopMaxPrice) {
                list = list.filter(p => p.price <= this.shopMaxPrice);
            }
            if (this.shopExpressShip) {
                list = list.filter(p => p.expressShip === true);
            }
            if (this.searchQuery && this.searchQuery.trim()) {
                const q = this.searchQuery.toLowerCase().trim();
                list = list.filter(p => p.name.toLowerCase().includes(q) || (p.brand && p.brand.toLowerCase().includes(q)) || (p.category && p.category.toLowerCase().includes(q)));
            }
            if (this.shopSortBy === 'bestseller') {
                list.sort((a, b) => (b.sold || 0) - (a.sold || 0));
            } else if (this.shopSortBy === 'price_asc') {
                list.sort((a, b) => a.price - b.price);
            } else if (this.shopSortBy === 'price_desc') {
                list.sort((a, b) => b.price - a.price);
            } else {
                list.sort((a, b) => b.id - a.id);
            }
            return list;
        },

        get shopTotalPages() {
            return Math.max(1, Math.ceil(this.filteredCatalogProducts.length / this.shopPageSize));
        },

        get paginatedCatalogProducts() {
            const start = (this.shopCurrentPage - 1) * this.shopPageSize;
            return this.filteredCatalogProducts.slice(start, start + this.shopPageSize);
        },

        // GETTERS CHO CAROUSEL HOMEPAGE VÀ PRODUCT DETAIL
        get bestSellingProducts() {
            if (!this.products || this.products.length === 0) return this.fallbackRelatedProducts;
            return [...this.products].sort((a, b) => (b.sold || 0) - (a.sold || 0)).slice(0, 8);
        },

        get similarProductsList() {
            if (!this.products || this.products.length === 0) return this.fallbackRelatedProducts;
            const curId = this.selectedProductDetailId;
            const cur = this.currentProductDetail;
            let list = this.products.filter(p => p.id !== curId);
            if (cur && cur.category) {
                const sameCat = list.filter(p => p.category === cur.category);
                const diffCat = list.filter(p => p.category !== cur.category);
                list = [...sameCat, ...diffCat];
            }
            if (list.length < 4) {
                list = [...list, ...this.fallbackRelatedProducts];
            }
            return list.slice(0, 8);
        },

        // 2. DỊCH VỤ MATRIX & BOOKING HELPERS
        get hotelTotalDays() {
            if (!this.serviceBookingForm.hotelCheckInDate || !this.serviceBookingForm.hotelCheckOutDate) return 1;
            const d1 = new Date(this.serviceBookingForm.hotelCheckInDate);
            const d2 = new Date(this.serviceBookingForm.hotelCheckOutDate);
            const diffTime = d2.getTime() - d1.getTime();
            const diffDays = Math.round(diffTime / (1000 * 3600 * 24));
            return diffDays > 0 ? diffDays : 1;
        },

        get hotelFee() {
            const base = (this.baseServicePrice !== undefined && this.baseServicePrice !== null) 
                ? Number(this.baseServicePrice) 
                : this.getPetHotelPriceByWeight(this.petBookingDetail.weight || 5);
            return base * this.hotelTotalDays;
        },

        get totalAddonsCost() {
            let cost = 0;
            if (this.serviceBookingForm.addOnMassage || (Array.isArray(this.serviceBookingForm.addons) && this.serviceBookingForm.addons.includes('massage'))) cost += 50000;
            if (this.serviceBookingForm.addOnFurDetangle || (Array.isArray(this.serviceBookingForm.addons) && this.serviceBookingForm.addons.includes('detangle'))) cost += 80000;
            if (this.serviceBookingForm.addOnWalk || (Array.isArray(this.serviceBookingForm.addons) && this.serviceBookingForm.addons.includes('walk'))) cost += 40000;
            return cost;
        },

        get petShipCost() {
            return (this.serviceBookingForm.petShip || this.serviceBookingForm.usePetShip || this.serviceBookingForm.needPetShip) ? 60000 : 0;
        },

        getGroomingUpgradeDiff() {
            if (this.groomingCutType === 'grooming') {
                return Math.max(0, this.getGroomingCutPrice() - this.getGroomingSpaPrice());
            } else if (this.groomingCutType === 'shave') {
                return Math.max(0, this.getGroomingShavePrice() - this.getGroomingSpaPrice());
            }
            return 0;
        },

        get totalServiceCost() {
            if (this.servicePricingTab === 'hotel') {
                return this.hotelFee + this.totalAddonsCost + this.petShipCost;
            } else {
                return this.getGroomingSpaPrice() + this.getGroomingUpgradeDiff() + this.totalAddonsCost + this.petShipCost;
            }
        },

        get depositAmount() {
            if (this.servicePricingTab === 'hotel') {
                return Math.round(this.totalServiceCost / 2);
            }
            return 0; // Grooming & Vaccine không tính cọc
        },

        get remainingAmount() {
            if (this.servicePricingTab === 'hotel') {
                return this.totalServiceCost - this.depositAmount;
            }
            return 0;
        },

        get currentServiceBookingCost() {
            return this.totalServiceCost;
        },

        toggleServiceAddon(addonId) {
            const idx = this.serviceBookingForm.addons.indexOf(addonId);
            if (idx > -1) this.serviceBookingForm.addons.splice(idx, 1);
            else this.serviceBookingForm.addons.push(addonId);
        },

        submitServiceBooking(isDirectCheckout = false) {
            if (this.serviceBookingForm.petShip && !this.serviceBookingForm.petShipCommitment) {
                alert('Vui lòng tích chọn xác nhận: "Tôi cam kết sẽ có mặt tại nhà vào các khung giờ trên để bàn giao/nhận lại bé" để điều phối xe PetShip!');
                this.bookingWizardStep = 2;
                return;
            }
            const pet = this.pets.find(p => p.id === Number(this.serviceBookingForm.petId)) || this.pets[0];
            const petWeight = pet ? (parseFloat(pet.weight) || 5) : (parseFloat(this.petBookingDetail.weight) || 5);
            const isHotel = (this.servicePricingTab === 'hotel');
            const totalCost = this.totalServiceCost;
            const deposit = isHotel ? this.depositAmount : totalCost;
            const remaining = isHotel ? this.remainingAmount : 0;
            const paymentType = isHotel ? 'deposit_50' : 'full';

            const bookingItem = {
                id: 'SERV-BOOK-' + Date.now(),
                name: (this.selectedBaseService ? this.selectedBaseService.name : (this.serviceBookingForm.serviceName || 'Dịch Vụ Thú Cưng PetCare360')),
                variant: (pet ? pet.name : 'Bé cưng') + ' (' + (isHotel ? (this.serviceBookingForm.hotelCheckInDate + ' -> ' + this.serviceBookingForm.hotelCheckOutDate) : (this.serviceBookingForm.date + ' ' + (this.serviceBookingForm.timeSlot || '09:30'))) + ')',
                price: deposit,
                depositPaid: deposit,
                depositAmount: isHotel ? deposit : 0,
                totalCost: totalCost,
                remainingBalance: remaining,
                paymentStatus: isHotel ? 'deposit_paid' : 'unpaid',
                statusText: isHotel ? 'Đã cọc 50%' : 'Chờ thanh toán',
                payment_type: paymentType,
                img: isHotel ? 'https://images.unsplash.com/photo-1548199973-03cce0bbc87b?auto=format&fit=crop&w=400&q=80' : 'https://images.unsplash.com/photo-1516734212186-a967f81ad0d7?auto=format&fit=crop&w=400&q=80',
                image: isHotel ? 'https://images.unsplash.com/photo-1548199973-03cce0bbc87b?auto=format&fit=crop&w=400&q=80' : 'https://images.unsplash.com/photo-1516734212186-a967f81ad0d7?auto=format&fit=crop&w=400&q=80',
                qty: 1,
                quantity: 1,
                isService: true,
                bookingDetails: {
                    petName: pet ? pet.name : 'Bơ',
                    petWeight: petWeight,
                    sizeTier: isHotel ? this.currentPetHotelTier : this.currentPetGroomingTier,
                    payment_type: paymentType,
                    basePrice: this.baseServicePrice,
                    totalCost: totalCost,
                    depositAmount: isHotel ? deposit : 0,
                    remainingBalance: remaining,
                    paymentStatus: isHotel ? 'deposit_paid' : 'unpaid',
                    branch: 'Cơ sở Chính: 88 Nguyễn Thị Minh Khai, Quận 1, TPHCM',
                    date: isHotel ? this.serviceBookingForm.hotelCheckInDate : this.serviceBookingForm.date,
                    checkInDate: isHotel ? this.serviceBookingForm.hotelCheckInDate : null,
                    checkOutDate: isHotel ? this.serviceBookingForm.hotelCheckOutDate : null,
                    checkInTime: isHotel ? this.serviceBookingForm.hotelCheckInTime : null,
                    checkOutTime: isHotel ? this.serviceBookingForm.hotelCheckOutTime : null,
                    totalDays: isHotel ? this.hotelTotalDays : 1,
                    slot: isHotel ? (this.serviceBookingForm.hotelCheckInTime + ' -> ' + this.serviceBookingForm.hotelCheckOutTime) : (this.serviceBookingForm.timeSlot || this.serviceBookingForm.slot),
                    addons: [
                        ...(this.serviceBookingForm.addOnMassage ? ['Tắm massage sục khí bọt Nano (+50.000đ)'] : []),
                        ...(this.serviceBookingForm.addOnFurDetangle ? ['Gỡ rối lông & Phục hồi keratin (+80.000đ)'] : []),
                        ...(this.serviceBookingForm.addOnWalk ? ['Dắt đi dạo sân cỏ tự nhiên 30p (+40.000đ)'] : [])
                    ],
                    needPetShip: !!(this.serviceBookingForm.usePetShip || this.serviceBookingForm.needPetShip),
                    petShipAddress: this.serviceBookingForm.petShipAddress,
                    notes: this.serviceBookingForm.specialNotes
                }
            };

            this.cart.push(bookingItem);

            const newOrderCode = '#' + Math.floor(100000 + Math.random() * 900000);
            const newOrderId = 'ORD-' + Math.floor(1000 + Math.random() * 9000);
            const todayStr = new Date().toLocaleDateString('vi-VN');

            const serviceOrder = {
                id: newOrderId,
                orderCode: newOrderCode,
                date: todayStr,
                status: 'pending',
                statusText: isHotel ? 'Đã cọc 50%' : 'Chờ thanh toán',
                payment_type: paymentType,
                badgeColor: isHotel ? 'bg-orange-100 text-orange-800 border-orange-200' : 'bg-blue-100 text-blue-800 border-blue-200',
                paymentMethod: isHotel ? 'Chuyển khoản / Cọc 50%' : 'Thanh toán trực tuyến 100%',
                paymentMethodLabel: isHotel ? ('Đã cọc 50% (' + this.formatCurrency(deposit) + ')') : 'Thanh toán 100%',
                paymentStatus: isHotel ? 'deposit_paid' : 'unpaid',
                total: totalCost,
                totalAmount: totalCost,
                depositAmount: isHotel ? deposit : 0,
                remainingBalance: remaining,
                customer: this.customerProfile.name,
                phone: this.customerProfile.phone,
                summary: bookingItem.name + (isHotel ? (' - Cọc: ' + this.formatCurrency(deposit) + ' (Còn: ' + this.formatCurrency(remaining) + ')') : (' - ' + this.formatCurrency(totalCost))),
                branch: 'Cơ sở Chính: 88 Nguyễn Thị Minh Khai, Quận 1, TPHCM',
                recipient: {
                    receiver: this.customerProfile.name,
                    phone: this.customerProfile.phone,
                    address: this.serviceBookingForm.petShipAddress || this.customerProfile.address
                },
                items: [bookingItem]
            };

            this.customerOrdersEnhanced.unshift(serviceOrder);
            this.orders.unshift(serviceOrder);

            this.appointments.unshift({
                id: 'APT-' + Math.floor(1000 + Math.random() * 9000),
                customer: this.customerProfile.name,
                customerName: this.customerProfile.name,
                customerPhone: this.customerProfile.phone,
                pet: pet ? pet.name : 'Bơ',
                petName: pet ? pet.name : 'Bơ',
                petType: pet ? (pet.species || pet.type) : 'Chó',
                service: bookingItem.name,
                serviceName: bookingItem.name,
                date: isHotel ? this.serviceBookingForm.hotelCheckInDate : this.serviceBookingForm.date,
                time: isHotel ? (this.serviceBookingForm.hotelCheckInTime + ' - ' + this.serviceBookingForm.hotelCheckOutTime) : (this.serviceBookingForm.timeSlot || '09:30'),
                branch: 'Cơ sở Chính: 88 Nguyễn Thị Minh Khai, Quận 1, TPHCM',
                status: 'CONFIRMED',
                paymentStatus: isHotel ? 'deposit_paid' : 'full_paid',
                depositAmount: isHotel ? deposit : 0,
                remainingBalance: remaining,
                note: isHotel ? ('Đã cọc 50% (' + this.formatCurrency(deposit) + '). Còn thu: ' + this.formatCurrency(remaining) + ' khi trả pet.') : 'Thanh toán 100% dịch vụ.'
            });

            if (isDirectCheckout) {
                this.activeCustomerTab = 'cart';
                this.cartStep = 2;
                window.scrollTo({ top: 0, behavior: 'smooth' });
            } else {
                alert('🛒 Đã thêm dịch vụ ' + bookingItem.name + ' vào giỏ hàng thành công! Bạn có thể tiếp tục mua sắm hoặc xem các dịch vụ khác.');
            }
        },

        addServiceBookingToCart() {
            this.submitServiceBooking(true);
        },

        openPetBookingDetailModal(petId) {
            const pet = this.pets.find(p => p.id === petId) || this.pets[0];
            if (pet) {
                this.petBookingDetail.petId = pet.id;
                this.petBookingDetail.name = pet.name;
                this.petBookingDetail.species = pet.species || pet.type || 'Chó';
                this.petBookingDetail.breed = pet.breed || 'Corgi';
                this.petBookingDetail.age = pet.age || '2 tuổi';
                this.petBookingDetail.gender = pet.gender || 'Đực';
                this.petBookingDetail.isNeutered = true;
                this.petBookingDetail.weight = Number(pet.weight) || 5.8;
                this.onPetWeightChange();
                this.petBookingDetail.conditions = pet.health || 'Khỏe mạnh bình thường';
                this.petBookingDetail.allergies = pet.allergies || 'Không dị ứng';
            }
            this.showPetBookingDetailModal = true;
        },

        onPetWeightChange() {
            const w = Number(this.petBookingDetail.weight) || 0;
            if (w < 5) this.petBookingDetail.suggestedCage = 'Size S (Phù hợp cún/mèo dưới 5kg, chuồng 60x45x50cm)';
            else if (w <= 10) this.petBookingDetail.suggestedCage = 'Size M (Phù hợp cún 5-10kg, chuồng 80x60x70cm)';
            else if (w <= 20) this.petBookingDetail.suggestedCage = 'Size L (Phù hợp cún 10-20kg, chuồng 100x75x85cm)';
            else this.petBookingDetail.suggestedCage = 'Size XL (Phù hợp cún lớn trên 20kg, phòng Penthouse 120x90x100cm)';
        },

        togglePersonalityTag(tag) {
            const idx = this.petBookingDetail.personalityTags.indexOf(tag);
            if (idx > -1) this.petBookingDetail.personalityTags.splice(idx, 1);
            else this.petBookingDetail.personalityTags.push(tag);
        },

        savePetBookingDetail() {
            this.showPetBookingDetailModal = false;
            alert('🎉 ĐÃ CẬP NHẬT PHIẾU THÔNG TIN THÚ CƯNG! Hồ sơ dịch vụ của bé ' + this.petBookingDetail.name + ' (' + this.petBookingDetail.suggestedCage + ') đã được đồng bộ vào đơn hàng.');
        },

        // 4. PETSHARE360 SOCIAL HELPERS
        handlePostMediaSelect(event) {
            const files = event.target.files;
            if (!files || files.length === 0) return;
            Array.from(files).forEach(file => {
                const isVideo = file.type.startsWith('video');
                const reader = new FileReader();
                reader.onload = (e) => {
                    this.newPostMediaList.push({
                        url: e.target.result,
                        type: isVideo ? 'video' : 'image',
                        name: file.name
                    });
                    this.newPostMedia = this.newPostMediaList[0]?.url || '';
                };
                reader.readAsDataURL(file);
            });
        },

        removePostMedia(index) {
            this.newPostMediaList.splice(index, 1);
            this.newPostMedia = this.newPostMediaList[0]?.url || '';
        },

        selectTaggedPet(pet) {
            this.selectedTaggedPet = pet;
            this.newPostPetId = pet ? pet.id : null;
        },

        insertEmoji(emoji) {
            this.newPostText = (this.newPostText || '') + emoji;
        },

        createSocialPost() {
            const text = (this.newPostText || '').trim();
            const hasMedia = this.newPostMediaList && this.newPostMediaList.length > 0;
            if (!text && !hasMedia) {
                alert('Vui lòng nhập nội dung hoặc thêm ảnh/video bài viết!');
                return;
            }
            const pet = this.selectedTaggedPet || this.pets.find(p => p.id === Number(this.newPostPetId)) || this.pets[0];
            const mediaUrls = hasMedia
                ? this.newPostMediaList.map(m => m.url)
                : (this.newPostMedia ? [this.newPostMedia] : []);

            const post = {
                id: Date.now(),
                authorId: this.customerProfile.id || 1,
                author: this.customerProfile.name,
                petName: pet ? pet.name : 'Bé Cưng',
                breed: pet ? pet.breed : 'Thú cưng',
                avatar: this.customerProfile.avatar,
                time: 'Vừa xong',
                content: this.newPostText,
                images: mediaUrls,
                likes: 0,
                isLiked: false,
                isSaved: false,
                likeAnimating: false,
                shares: 0,
                comments: []
            };
            this.socialPosts.unshift(post);
            this.newPostText = '';
            this.newPostMediaList = [];
            this.newPostMedia = '';
            this.selectedTaggedPet = null;
            this.newPostPetId = null;
            this.tagPetPopoverOpen = false;
            this.emojiPickerOpen = false;
            if (this.$refs && this.$refs.postFileInput) {
                this.$refs.postFileInput.value = '';
            }
            this.showToast('🎉 Đăng bài viết lên PetShare360 thành công!');
        },

        toggleLikePost(postId) {
            const p = this.socialPosts.find(item => item.id === postId);
            if (p) {
                p.isLiked = !p.isLiked;
                p.likes += p.isLiked ? 1 : -1;
                p.likeAnimating = true;
                setTimeout(() => { p.likeAnimating = false; }, 400);
            }
        },

        addCommentToPost(postId, commentInputEl) {
            let text = '';
            if (typeof commentInputEl === 'string') {
                text = commentInputEl.trim();
            } else if (commentInputEl && commentInputEl.value !== undefined) {
                text = commentInputEl.value.trim();
            } else if (this.quickCommentText && this.quickCommentText[postId]) {
                text = this.quickCommentText[postId].trim();
            }
            if (!text) return;
            const p = this.socialPosts.find(item => item.id === postId);
            if (p) {
                if (!p.comments) p.comments = [];
                p.comments.push({
                    id: Date.now(),
                    user: this.customerProfile.name,
                    avatar: this.customerProfile.avatar,
                    text: text,
                    time: 'Vừa xong'
                });
                if (commentInputEl && commentInputEl.value !== undefined) {
                    commentInputEl.value = '';
                }
                if (this.quickCommentText) {
                    this.quickCommentText[postId] = '';
                }
                this.showToast('💬 Đã gửi bình luận của bạn!');
            }
        },

        copyPostLink(postId) {
            const p = this.socialPosts.find(item => item.id === postId);
            if (p) p.shares++;
            const url = window.location.origin + window.location.pathname + '#post-' + postId;
            if (navigator.clipboard && navigator.clipboard.writeText) {
                navigator.clipboard.writeText(url).catch(() => {});
            }
            this.openShareMenuPostId = null;
            this.openPostOptionsId = null;
            this.showToast('📋 Đã sao chép liên kết bài viết vào bộ nhớ tạm!');
        },

        shareViaDevice(post) {
            const url = window.location.origin + window.location.pathname + '#post-' + post.id;
            if (navigator.share) {
                navigator.share({
                    title: 'PetShare360 - Bài viết từ ' + post.author,
                    text: (post.content || '').slice(0, 100) + '...',
                    url: url
                }).then(() => {
                    post.shares++;
                }).catch(() => {});
            } else {
                this.copyPostLink(post.id);
            }
            this.openShareMenuPostId = null;
        },

        toggleSavePost(postId) {
            const p = this.socialPosts.find(item => item.id === postId);
            if (p) {
                p.isSaved = !p.isSaved;
                this.openPostOptionsId = null;
                this.showToast(p.isSaved ? '🔖 Đã lưu bài viết vào bộ sưu tập!' : 'Đã bỏ lưu bài viết.');
            }
        },

        reportPost(postId) {
            this.openPostOptionsId = null;
            this.showToast('🚩 Đã ghi nhận báo cáo. Đội ngũ kiểm duyệt PetCare360 sẽ rà soát bài viết này!');
        },

        deleteSocialPost(postId) {
            this.openPostOptionsId = null;
            if (confirm('Bạn có chắc chắn muốn xóa bài viết này không?')) {
                this.socialPosts = this.socialPosts.filter(p => p.id !== postId);
                this.showToast('🗑️ Đã xóa bài viết khỏi PetShare360.');
            }
        },

        openLightbox(images, startIndex = 0) {
            if (!images || images.length === 0) return;
            this.lightboxImages = images;
            this.lightboxActiveIndex = startIndex || 0;
            this.showLightboxModal = true;
        },

        closeLightbox() {
            this.showLightboxModal = false;
        },

        lightboxNext() {
            if (!this.lightboxImages || this.lightboxImages.length === 0) return;
            this.lightboxActiveIndex = (this.lightboxActiveIndex + 1) % this.lightboxImages.length;
        },

        lightboxPrev() {
            if (!this.lightboxImages || this.lightboxImages.length === 0) return;
            this.lightboxActiveIndex = (this.lightboxActiveIndex - 1 + this.lightboxImages.length) % this.lightboxImages.length;
        },

        loadMorePosts() {
            if (this.isLoadingMorePosts) return;
            if (this.feedVisibleCount >= this.socialPosts.length) return;
            this.isLoadingMorePosts = true;
            setTimeout(() => {
                this.feedVisibleCount += 2;
                this.isLoadingMorePosts = false;
            }, 600);
        },

        handleFeedScroll() {
            if (this.activeCustomerTab !== 'petshare') return;
            const scrollY = window.scrollY || window.pageYOffset;
            const totalHeight = document.documentElement.scrollHeight;
            const windowHeight = window.innerHeight;
            if (scrollY + windowHeight >= totalHeight - 350) {
                this.loadMorePosts();
            }
        },

        toggleStreakCheckItem(task) {
            task.completed = !task.completed;
            if (task.completed) {
                this.showToast('🎉 Tuyệt vời! Bạn nhận được +' + task.points + ' PetPoints từ nhiệm vụ chăm sóc!');
            } else {
                this.showToast('Đã hủy hoàn thành nhiệm vụ.');
            }
        },

        redeemStreakReward(title, points) {
            if (confirm('Bạn có muốn dùng ' + points + ' PetPoints để đổi ưu đãi: "' + title + '" không?')) {
                this.showToast('🎁 Đổi quà thành công! Mã voucher đã được lưu vào Ví Voucher của bạn.');
            }
        },

        // 5. PETSHOW360 CAMERA HELPERS
        takeLiveSnapshot() {
            alert('📸 ĐÃ CHỤP KHOẢNH KHẮC BÉ! Ảnh chụp chất lượng 1080p đã được tự động lưu vào Thư viện kỷ niệm bé trên PetCare360.');
        },

        toggleLiveCameraAngle() {
            this.liveCameraAngle = (this.liveCameraAngle + 90) % 360;
            alert('🔄 Đã xoay góc camera 360° sang hướng ' + this.liveCameraAngle + '°');
        },

        sendStaffMessage(promptMsg) {
            const msg = prompt('Nhập lời nhắn gửi đến nhân viên chăm sóc bé:', promptMsg || '');
            if (msg) {
                alert('✅ Đã gửi tin nhắn đến KTV ca trực: "' + msg + '". Nhân viên sẽ phản hồi qua Zalo / ứng dụng trong 5 phút.');
            }
        },

        // 6. ORDERS DASHBOARD HELPERS
        get filteredCustomerOrdersList() {
            if (this.orderFilterStatus === 'all') return this.customerOrdersEnhanced;
            return this.customerOrdersEnhanced.filter(o => o.status === this.orderFilterStatus);
        },

        openOrderCheckoutSummary(ord) {
            if (!ord) return;
            this.selectedOrderForDetail = ord;
            this.activeOrderSummary = ord;
            this.showOrderSummaryModal = true;
        },

        getOrderModalData() {
            const ord = this.activeOrderSummary || this.selectedOrderForDetail || (this.customerOrdersEnhanced && this.customerOrdersEnhanced[0]) || {};
            const profile = this.customerProfile || {};
            const defAddr = (this.addresses && this.addresses.find(a => a.isDefault)) || (this.addresses && this.addresses[0]) || {};

            const recipient = ord.recipient || {
                name: profile.name || defAddr.name || 'Nguyễn Phương Thảo',
                phone: profile.phone || defAddr.phone || '0988 123 456',
                address: defAddr.fullAddress || profile.address || 'Căn hộ 12.04 Tòa Park 6, Vinhomes Central Park, Bình Thạnh, TP.HCM'
            };

            let items = [];
            if (ord.items && Array.isArray(ord.items) && ord.items.length > 0) {
                items = ord.items.map(it => ({
                    name: it.name || 'Sản phẩm PetCare360',
                    variant: it.variant || it.variantLabel || 'Tiêu chuẩn',
                    qty: it.qty || it.quantity || 1,
                    price: it.price || it.unitPrice || 0,
                    img: it.image || it.img || this.getItemImage(it),
                    image: it.image || it.img || this.getItemImage(it)
                }));
            } else if (typeof ord.items === 'string') {
                items = [{
                    name: ord.items,
                    variant: 'Tiêu chuẩn',
                    qty: 1,
                    price: ord.total || 350000,
                    img: 'https://images.unsplash.com/photo-1543466835-00a7907e9de1?auto=format&fit=crop&w=300&q=80',
                    image: 'https://images.unsplash.com/photo-1543466835-00a7907e9de1?auto=format&fit=crop&w=300&q=80'
                }];
            } else {
                items = [{
                    name: 'Thức Ăn Hạt Royal Canin Mini Adult (Chó Nhỏ)',
                    variant: '3kg - Vị Cá Hồi',
                    qty: 1,
                    price: 520000,
                    img: 'https://images.unsplash.com/photo-1589924691995-400dc9ecc119?auto=format&fit=crop&w=200&q=80',
                    image: 'https://images.unsplash.com/photo-1589924691995-400dc9ecc119?auto=format&fit=crop&w=200&q=80'
                }];
            }

            const total = ord.total || items.reduce((sum, i) => sum + (i.price * i.qty), 0);
            const shippingFee = (ord.shippingFee !== undefined && ord.shippingFee !== null) ? ord.shippingFee : 35000;
            const discount = ord.discount || 0;
            const subtotal = ord.subtotal || (total - shippingFee + discount > 0 ? total - shippingFee + discount : total);

            return {
                id: ord.id || 'ORD-8891',
                orderCode: ord.orderCode || ord.id || '#157817',
                date: ord.date || '27/10/2026',
                status: ord.status || 'shipping',
                statusText: ord.statusText || 'Đang giao hàng',
                badgeColor: ord.badgeColor || 'bg-indigo-100 text-indigo-800 border-indigo-200',
                paymentMethod: ord.paymentMethod || 'Chuyển khoản VietQR',
                paymentStatus: ord.paymentStatus || 'Đã thanh toán',
                shipper: ord.shipper || { name: 'Nguyễn Văn Hùng', phone: '0988 777 666' },
                recipient: {
                    name: recipient.name || 'Nguyễn Phương Thảo',
                    phone: recipient.phone || '0988 123 456',
                    address: recipient.address || '125 Hoàng Quốc Việt, Cầu Giấy, Hà Nội'
                },
                items: items,
                subtotal: subtotal,
                shippingFee: shippingFee,
                discount: discount,
                total: total
            };
        },

        reorderItems(ord) {
            if (ord.items && ord.items.length > 0) {
                ord.items.forEach(it => {
                    const rImg = it.image || it.img || this.getItemImage(it);
                    this.cart.push({
                        id: 'REORD-' + Date.now() + '-' + Math.random(),
                        name: it.name,
                        variant: it.variant || 'Tiêu chuẩn',
                        price: it.price,
                        qty: it.qty,
                        quantity: it.qty,
                        img: rImg,
                        image: rImg,
                        isService: false
                    });
                });
                this.activeCustomerTab = 'cart';
                this.cartStep = 2;
                alert('🎉 Đã thêm lại toàn bộ ' + ord.items.length + ' sản phẩm vào giỏ hàng và chuyển đến trang thanh toán!');
                window.scrollTo({ top: 0, behavior: 'smooth' });
            }
        },

        openReviewModal(ord) {
            this.reviewOrderData = {
                orderId: ord.id,
                productName: ord.items[0] ? ord.items[0].name : 'Sản phẩm PetCare360',
                rating: 5,
                comment: '',
                photos: []
            };
            this.showReviewModal = true;
        },

        submitReview() {
            this.showReviewModal = false;
            alert('⭐ Cảm ơn bạn đã đánh giá ' + this.reviewOrderData.rating + ' sao cho đơn hàng ' + this.reviewOrderData.orderId + '! Bạn được cộng 50 điểm thưởng Loyalty.');
        },

        openRefundModal(ord) {
            this.refundOrderData = {
                orderId: ord.id,
                reason: 'Sản phẩm lỗi/hư hỏng khi vận chuyển',
                details: '',
                evidence: ''
            };
            this.showRefundModal = true;
        },

        submitRefund() {
            this.showRefundModal = false;
            alert('📩 Đã gửi yêu cầu Trả hàng / Hoàn tiền cho đơn ' + this.refundOrderData.orderId + '. Bộ phận CSKH sẽ liên hệ xác minh trong 2 giờ làm việc.');
        },

        openPODModal(ord) {
            this.currentPOD = {
                photo: ord.podPhoto || 'https://images.unsplash.com/photo-1549465220-1a8b9238cd48?auto=format&fit=crop&w=600&q=80',
                shipper: ord.shipper ? ord.shipper.name : 'Shipper PetShip360',
                phone: ord.shipper ? ord.shipper.phone : '0988 777 666',
                time: ord.date + ' 14:35'
            };
            this.showPODModal = true;
        },

        // 7. GIỎ HÀNG 5 BƯỚC & CHECKOUT LOGIC HELPERS
        goToCartStep(step) {
            this.cartStep = step;
            window.scrollTo({ top: 0, behavior: 'smooth' });
        },

        // Item classification
        isProductItem(item) {
            return !!(item && !item.isService);
        },

        isHotelItem(item) {
            if (!item || !item.isService) return false;
            if (item.serviceType === 'hotel' || item.serviceCategory === 'hotel') return true;
            if (item.payment_type === 'deposit_50' || item.bookingDetails?.payment_type === 'deposit_50') return true;
            const n = ((item.name || '') + ' ' + (item.serviceName || '')).toLowerCase();
            return n.includes('hotel') || n.includes('khách sạn') || n.includes('lưu trú') || n.includes('daycare');
        },

        isOtherServiceItem(item) {
            if (!item || !item.isService) return false;
            return !this.isHotelItem(item);
        },

        // State Analysis Getters (Requirement 1.1)
        get hasProduct() {
            return this.cart.some(it => this.isProductItem(it));
        },

        get hasHotel() {
            return this.cart.some(it => this.isHotelItem(it));
        },

        get hasOtherService() {
            return this.cart.some(it => this.isOtherServiceItem(it));
        },

        get hasService() {
            return this.hasHotel || this.hasOtherService;
        },

        get isMixedCart() {
            return this.hasProduct && this.hasService;
        },

        get serviceCartItems() {
            return this.cart.filter(it => it.isService);
        },

        get servicePetShipAddress() {
            const srv = this.cart.find(it => it.isService && (it.bookingDetails?.needPetShip || it.needPetShip));
            if (srv) {
                return srv.bookingDetails?.petShipAddress || srv.petShipAddress || this.checkoutShippingForm.address || 'Địa chỉ khách hàng yêu cầu';
            }
            return null;
        },

        // Checkout Math (Requirement 1.3 & 1.4)
        get totalProduct() {
            return this.cart
                .filter(it => this.isProductItem(it))
                .reduce((sum, it) => sum + ((Number(it.price) || 0) * (Number(it.qty || it.quantity) || 1)), 0);
        },

        get totalOtherService() {
            return this.cart
                .filter(it => this.isOtherServiceItem(it))
                .reduce((sum, it) => {
                    const cost = Number(it.totalCost || it.bookingDetails?.totalCost || it.price) || 0;
                    const qty = Number(it.qty || it.quantity) || 1;
                    return sum + (cost * qty);
                }, 0);
        },

        get totalHotel() {
            return this.cart
                .filter(it => this.isHotelItem(it))
                .reduce((sum, it) => {
                    let cost = Number(it.totalCost || it.bookingDetails?.totalCost) || 0;
                    if (!cost) {
                        cost = (it.payment_type === 'deposit_50' || it.bookingDetails?.payment_type === 'deposit_50') ? (Number(it.price) * 2) : Number(it.price);
                    }
                    const qty = Number(it.qty || it.quantity) || 1;
                    return sum + (cost * qty);
                }, 0);
        },

        get hotelDeposit() {
            return Math.round(this.totalHotel / 2);
        },

        get effectiveShippingFee() {
            // Biến shippingFee CHỈ được cộng vào nếu hasProduct = true VÀ user chọn "Giao tận nơi".
            // Tuyệt đối KHÔNG gộp phí PetShip vào biến shippingFee này.
            if (this.hasProduct && this.deliveryMethod === 'door') {
                return this.baseShippingFee || 35000;
            }
            return 0;
        },

        get shippingFee() {
            return this.effectiveShippingFee;
        },

        get cartSubtotal() {
            return this.totalProduct + this.totalOtherService + this.totalHotel;
        },

        // Voucher Stacking & Discounts (Requirement 3.3)
        get shippingDiscount() {
            if (!this.appliedVouchers.shipping || this.effectiveShippingFee === 0) return 0;
            const v = this.appliedVouchers.shipping;
            if (v.discountType === 'fixed') {
                return Math.min(this.effectiveShippingFee, Number(v.discountAmount) || 0);
            }
            return 0;
        },

        get orderDiscount() {
            if (!this.appliedVouchers.order) return 0;
            const v = this.appliedVouchers.order;
            const base = this.cartSubtotal;
            if (v.discountType === 'fixed') {
                return Math.min(base, Number(v.discountAmount) || 0);
            } else if (v.discountType === 'percent') {
                let val = Math.round(base * ((Number(v.discountPercent) || 0) / 100));
                if (v.maxDiscount) val = Math.min(val, Number(v.maxDiscount));
                return Math.min(base, val);
            }
            return 0;
        },

        get totalDiscount() {
            return this.shippingDiscount + this.orderDiscount;
        },

        get grandTotal() {
            const sum = this.totalProduct + this.totalOtherService + this.totalHotel + this.effectiveShippingFee;
            return Math.max(0, sum - this.totalDiscount);
        },

        get currentPayment() {
            // Số tiền thực tế phải trả ngay: totalProduct + totalOtherService + hotelDeposit + shippingFee - discounts
            const upfront = this.totalProduct + this.totalOtherService + this.hotelDeposit + this.effectiveShippingFee;
            return Math.max(0, upfront - this.totalDiscount);
        },

        get remainingBalance() {
            // Số tiền thu sau tại cơ sở: totalHotel - hotelDeposit
            return Math.max(0, this.totalHotel - this.hotelDeposit);
        },

        get finalCartTotal() {
            return this.currentPayment;
        },

        // Voucher Wallet Methods (Requirement 3.1 & 3.2)
        get hasAppliedVouchers() {
            return !!(this.appliedVouchers.shipping || this.appliedVouchers.order);
        },

        openVoucherWallet() {
            this.voucherWalletModalOpen = true;
            this.voucherSearchInput = '';
        },

        isVoucherEligible(v) {
            if (!v) return { eligible: false, reason: 'Voucher không tồn tại' };
            if (v.type === 'shipping') {
                if (!this.hasProduct) {
                    return { eligible: false, reason: 'Chỉ áp dụng cho đơn có Sản phẩm vật lý' };
                }
                if (this.deliveryMethod !== 'door') {
                    return { eligible: false, reason: 'Chỉ áp dụng khi chọn Giao hàng tận nơi' };
                }
                if (this.totalProduct < (v.minOrder || 0)) {
                    return { eligible: false, reason: 'Đơn sản phẩm chưa đạt tối thiểu ' + this.formatCurrency(v.minOrder) };
                }
                return { eligible: true };
            } else {
                if (v.requiresHotel && !this.hasHotel) {
                    return { eligible: false, reason: 'Chỉ áp dụng cho đơn có Pet Hotel 5 Sao' };
                }
                if (this.cartSubtotal < (v.minOrder || 0)) {
                    return { eligible: false, reason: 'Chưa đạt giá trị đơn tối thiểu ' + this.formatCurrency(v.minOrder) };
                }
                return { eligible: true };
            }
        },

        applyVoucher(v) {
            const check = this.isVoucherEligible(v);
            if (!check.eligible) {
                alert('Không thể áp dụng: ' + check.reason);
                return;
            }
            if (v.type === 'shipping') {
                this.appliedVouchers.shipping = v;
            } else {
                this.appliedVouchers.order = v;
            }
        },

        removeVoucher(type) {
            if (type === 'shipping') this.appliedVouchers.shipping = null;
            else if (type === 'order') this.appliedVouchers.order = null;
        },

        applyManualVoucherCode() {
            const code = (this.voucherSearchInput || '').trim().toUpperCase();
            if (!code) return;
            const v = this.availableVouchers.find(it => it.code.toUpperCase() === code);
            if (v) {
                const check = this.isVoucherEligible(v);
                if (!check.eligible) {
                    alert('Mã ' + code + ' chưa thỏa mãn điều kiện: ' + check.reason);
                } else {
                    this.applyVoucher(v);
                    alert('🎉 Áp dụng thành công voucher ' + code + '!');
                    this.voucherSearchInput = '';
                }
            } else {
                if (code === 'PET360' || code === 'GIAM50K') {
                    const customV = {
                        code: code,
                        type: 'order',
                        title: 'Mã giảm giá ' + code,
                        discountAmount: 50000,
                        discountType: 'fixed',
                        minOrder: 200000,
                        description: 'Giảm 50.000đ cho đơn từ 200k',
                        expiry: '31/12/2026'
                    };
                    this.appliedVouchers.order = customV;
                    alert('🎉 Áp dụng thành công mã giảm 50.000đ!');
                    this.voucherSearchInput = '';
                } else {
                    alert('Mã khuyến mãi "' + code + '" không tồn tại hoặc đã hết hạn.');
                }
            }
        },

        applyCoupon() {
            this.voucherSearchInput = this.couponCode;
            this.applyManualVoucherCode();
        },

        // Form Validation Methods (Requirement 2.1)
        onCityChange() {
            const prov = this.vnProvinces.find(p => p.name === this.checkoutShippingForm.city);
            if (prov && prov.districts && prov.districts.length > 0) {
                this.checkoutShippingForm.district = prov.districts[0].name;
                this.onDistrictChange();
            }
        },

        onDistrictChange() {
            const prov = this.vnProvinces.find(p => p.name === this.checkoutShippingForm.city);
            if (prov) {
                const dist = prov.districts.find(d => d.name === this.checkoutShippingForm.district);
                if (dist && dist.wards && dist.wards.length > 0) {
                    this.checkoutShippingForm.ward = dist.wards[0];
                }
            }
        },

        get currentProvinceDistricts() {
            const prov = this.vnProvinces.find(p => p.name === this.checkoutShippingForm.city);
            return prov ? prov.districts : [];
        },

        get currentDistrictWards() {
            const prov = this.vnProvinces.find(p => p.name === this.checkoutShippingForm.city);
            if (!prov) return [];
            const dist = prov.districts.find(d => d.name === this.checkoutShippingForm.district);
            return dist ? dist.wards : [];
        },

        get checkoutFormErrors() {
            const errors = {};
            const f = this.checkoutShippingForm;
            const t = f.touched || {};
            const vnPhoneRegex = /^(0[35789])[0-9]{8}$/;

            if (this.hasProduct) {
                if (t.name) {
                    if (!f.name || f.name.trim().length < 2) {
                        errors.name = 'Vui lòng nhập họ tên người nhận (tối thiểu 2 ký tự)';
                    }
                }
                if (t.phone) {
                    const cleanPhone = (f.phone || '').trim().replace(/\s/g, '');
                    if (!cleanPhone) {
                        errors.phone = 'Vui lòng nhập số điện thoại người nhận';
                    } else if (!vnPhoneRegex.test(cleanPhone)) {
                        errors.phone = 'Số điện thoại không đúng định dạng VN (10 số, bắt đầu 03, 05, 07, 08, 09)';
                    }
                }
                if (this.deliveryMethod === 'door') {
                    if (t.address && (!f.address || f.address.trim().length < 5)) {
                        errors.address = 'Vui lòng nhập số nhà, tên đường chi tiết (tối thiểu 5 ký tự)';
                    }
                    if (t.city && (!f.city || !f.city.trim())) {
                        errors.city = 'Vui lòng chọn Tỉnh/Thành phố';
                    }
                    if (t.district && (!f.district || !f.district.trim())) {
                        errors.district = 'Vui lòng chọn Quận/Huyện';
                    }
                    if (t.ward && (!f.ward || !f.ward.trim())) {
                        errors.ward = 'Vui lòng chọn Phường/Xã';
                    }
                }
            }
            return errors;
        },

        get isModalCheckoutValid() {
            const f = this.checkoutForm;
            if (!f) return false;
            const cleanPhone = (f.phone || '').trim().replace(/\s/g, '');
            const vnPhoneRegex = /^(0[35789])[0-9]{8}$/;
            if (!f.name || f.name.trim().length < 2) return false;
            if (!cleanPhone || !vnPhoneRegex.test(cleanPhone)) return false;
            if (this.hasProduct) {
                if (!f.address || f.address.trim().length < 5) return false;
            }
            return true;
        },

        get isCheckoutShippingFormValid() {
            if (!this.hasProduct) return true;
            const f = this.checkoutShippingForm;
            const cleanPhone = (f.phone || '').trim().replace(/\s/g, '');
            const vnPhoneRegex = /^(0[35789])[0-9]{8}$/;
            if (!f.name || f.name.trim().length < 2) return false;
            if (!cleanPhone || !vnPhoneRegex.test(cleanPhone)) return false;
            if (this.deliveryMethod === 'door') {
                if (!f.address || f.address.trim().length < 5) return false;
                if (!f.city || !f.city.trim()) return false;
                if (!f.district || !f.district.trim()) return false;
                if (!f.ward || !f.ward.trim()) return false;
            }
            return true;
        },

        touchAllCheckoutFields() {
            this.checkoutShippingForm.touched = {
                name: true,
                phone: true,
                address: true,
                city: true,
                district: true,
                ward: true
            };
        },

        setPetShipMode(usePetShip) {
            this.checkoutPetShipMode = usePetShip ? 'petship' : 'facility';
            if (usePetShip) {
                if (!this.petShipAddress.district && this.petShipDistricts.length > 0) {
                    this.petShipAddress.district = this.petShipDistricts[0].name;
                }
                if (!this.petShipAddress.ward) {
                    this.onPetShipDistrictChange();
                }
            }
        },

        onPetShipDistrictChange() {
            this.petShipAddressTouched.district = true;
            const wards = this.petShipWards;
            if (wards.length > 0 && !wards.includes(this.petShipAddress.ward)) {
                this.petShipAddress.ward = wards[0];
            } else if (wards.length === 0) {
                this.petShipAddress.ward = '';
            }
        },

        onToggleSyncWithShippingAddress() {
            if (this.syncWithShippingAddress) {
                if (this.checkoutShippingForm) {
                    this.petShipAddress.street = this.checkoutShippingForm.address || '';
                    if (this.checkoutShippingForm.district) {
                        this.petShipAddress.district = this.checkoutShippingForm.district;
                    }
                    if (this.checkoutShippingForm.ward) {
                        this.petShipAddress.ward = this.checkoutShippingForm.ward;
                    }
                    this.petShipAddressTouched.street = true;
                    this.petShipAddressTouched.district = true;
                    this.petShipAddressTouched.ward = true;
                }
            }
        },

        proceedToPaymentStep() {
            if (this.hasProduct) {
                this.touchAllCheckoutFields();
            }
            if (this.hasService) {
                this.checkoutBookingContactTouched.name = true;
                this.checkoutBookingContactTouched.phone = true;
            }
            if (this.hasPetShip) {
                this.petShipAddressTouched.street = true;
                this.petShipAddressTouched.district = true;
                this.petShipAddressTouched.ward = true;
            }
            if (!this.isStep2CheckoutValid) {
                alert('⚠️ Vui lòng hoàn tất đầy đủ thông tin nhận hàng / lịch hẹn hợp lệ trước khi tiếp tục!');
                return;
            }
            this.goToCartStep(3);
        },

        // VietQR Dynamic Generator (Requirement 2.2)
        get vietQrUrl() {
            const bankId = 'MB';
            const accountNo = '888899996666';
            const template = 'compact2';
            const amount = (this.currentPendingOrder ? this.currentPendingOrder.amount_paid : this.currentPayment) || 0;
            const orderCode = (this.currentPendingOrder ? this.currentPendingOrder.orderCode : this.completedOrderNumber) || '#DH157817';
            const cleanCode = orderCode.replace('#', '');
            const memo = encodeURIComponent('PETCARE360 ' + cleanCode);
            const accountName = encodeURIComponent('CT CP PETCARE360 VIETNAM');
            return `https://img.vietqr.io/image/${bankId}-${accountNo}-${template}.png?amount=${amount}&addInfo=${memo}&accountName=${accountName}`;
        },

        get formattedCountdown() {
            const m = Math.floor(this.orderCountdownSeconds / 60);
            const s = this.orderCountdownSeconds % 60;
            return (m < 10 ? '0' : '') + m + ':' + (s < 10 ? '0' : '') + s;
        },

        startOrderCountdown() {
            if (this.orderCountdownTimer) clearInterval(this.orderCountdownTimer);
            this.orderCountdownSeconds = 900; // 15 phút
            this.orderCountdownTimer = setInterval(() => {
                if (this.orderCountdownSeconds > 0) {
                    this.orderCountdownSeconds--;
                } else {
                    clearInterval(this.orderCountdownTimer);
                    this.handleOrderTimeout();
                }
            }, 1000);
        },

        handleOrderTimeout() {
            if (this.currentPendingOrder && this.currentPendingOrder.status === 'PENDING_PAYMENT') {
                this.currentPendingOrder.status = 'CANCELLED';
                this.currentPendingOrder.statusText = 'Đã hủy (Hết thời gian giữ chỗ 15p)';
                this.currentPendingOrder.badgeColor = 'bg-rose-100 text-rose-800 border-rose-200';
                this.releaseStock(this.currentPendingOrder);
                alert('⚠️ Đơn hàng ' + this.currentPendingOrder.orderCode + ' đã hết 15 phút giữ chỗ và tự động bị hủy. Toàn bộ tồn kho đã được hoàn trả.');
            }
        },

        holdStockForCart() {
            this.cart.forEach(item => {
                if (this.isProductItem(item)) {
                    const prod = this.products.find(p => p.id === item.id);
                    if (prod) {
                        const qty = Number(item.qty || item.quantity) || 1;
                        if (typeof prod.stock === 'number') {
                            prod.stock = Math.max(0, prod.stock - qty);
                        }
                        if (typeof prod.stockQ1 === 'number') {
                            prod.stockQ1 = Math.max(0, prod.stockQ1 - qty);
                        }
                        prod.reservedStock = (prod.reservedStock || 0) + qty;
                    }
                }
            });
            this.orderStockHeld = true;
        },

        releaseStock(order) {
            if (!order || !order.items) return;
            order.items.forEach(item => {
                if (this.isProductItem(item)) {
                    const prod = this.products.find(p => p.id === item.id);
                    if (prod) {
                        const qty = Number(item.qty || item.quantity) || 1;
                        if (typeof prod.stock === 'number') {
                            prod.stock += qty;
                        }
                        if (typeof prod.stockQ1 === 'number') {
                            prod.stockQ1 += qty;
                        }
                        if (prod.reservedStock) {
                            prod.reservedStock = Math.max(0, prod.reservedStock - qty);
                        }
                    }
                }
            });
            this.orderStockHeld = false;
        },

        deductStockPermanently(order) {
            if (!order || !order.items) return;
            order.items.forEach(item => {
                const qty = Number(item.qty || item.quantity) || 1;
                if (this.isProductItem(item)) {
                    const prod = this.products.find(p => p.id === item.id);
                    if (prod && prod.reservedStock) {
                        prod.reservedStock = Math.max(0, prod.reservedStock - qty);
                    }
                }
                // Đồng bộ trừ tồn kho thực tế trong Inventory Management
                if (this.inventoryItems && Array.isArray(this.inventoryItems)) {
                    const itemName = (item.name || item.title || '').toLowerCase();
                    const inv = this.inventoryItems.find(i => 
                        i.id === item.id || 
                        (i.sku && item.sku && i.sku === item.sku) ||
                        (itemName && i.name && i.name.toLowerCase().includes(itemName)) ||
                        (itemName && i.name && itemName.includes(i.name.toLowerCase()))
                    );
                    if (inv) {
                        const cur = Number(inv.stock_quantity ?? inv.stock) || 0;
                        const newStock = Math.max(0, cur - qty);
                        inv.stock = newStock;
                        inv.stock_quantity = newStock;
                        if (newStock <= 0) {
                            inv.status = 'out_of_stock';
                            inv.statusLabel = 'Hết hàng';
                        } else if (newStock < 10) {
                            inv.status = 'low_stock';
                            inv.statusLabel = 'Sắp hết';
                        } else {
                            inv.status = 'in_stock';
                            inv.statusLabel = 'Còn hàng';
                        }
                    }
                }
            });
            this.orderStockHeld = false;
        },

        // Finalize Order (Requirement 1.6 & 2.3)
        finalizeOrder() {
            this.completedOrderNumber = '#' + Math.floor(100000 + Math.random() * 900000);
            this.completedOrderDate = new Date().toLocaleDateString('vi-VN');

            // Hold Stock for 15 mins
            this.holdStockForCart();

            let paymentType = 'product_only';
            if (this.hasProduct && this.hasService) {
                paymentType = 'mixed_cart';
            } else if (this.hasHotel) {
                paymentType = 'hotel_deposit';
            } else if (this.hasOtherService) {
                paymentType = 'service_full';
            }

            const newOrder = {
                id: 'ORD-' + Math.floor(1000 + Math.random() * 9000),
                orderCode: this.completedOrderNumber,
                date: this.completedOrderDate,
                status: 'PENDING_PAYMENT',
                statusText: 'Chờ thanh toán (Giữ chỗ 15p)',
                badgeColor: 'bg-amber-100 text-amber-800 border-amber-200',
                payment_type: paymentType,
                has_mixed_cart: this.hasProduct && this.hasService,
                amount_paid: this.currentPayment,
                balance_due: this.remainingBalance,
                total: this.grandTotal,
                grandTotal: this.grandTotal,
                currentPayment: this.currentPayment,
                remainingBalance: this.remainingBalance,
                subtotal: this.cartSubtotal,
                totalProduct: this.totalProduct,
                totalOtherService: this.totalOtherService,
                totalHotel: this.totalHotel,
                hotelDeposit: this.hotelDeposit,
                shippingFee: this.effectiveShippingFee,
                shippingDiscount: this.shippingDiscount,
                orderDiscount: this.orderDiscount,
                totalDiscount: this.totalDiscount,
                appliedVouchers: { ...this.appliedVouchers },
                paymentMethod: this.paymentMethod,
                paymentMethodLabel: this.paymentMethod === 'vietqr' ? 'Chuyển khoản VietQR MB Bank' : (this.paymentMethod === 'atm' ? 'Thẻ ATM / Internet Banking' : (this.paymentMethod === 'visa' ? 'Thẻ Quốc tế Visa/Mastercard' : (this.paymentMethod === 'ewallet' ? 'Ví điện tử' : 'Thanh toán COD'))),
                paymentStatus: 'unpaid',
                pet_ship_address: this.hasPetShip ? ((this.petShipAddress.street || '') + ', ' + (this.petShipAddress.ward || '') + ', ' + (this.petShipAddress.district || '') + ', TP. Hồ Chí Minh') : null,
                recipient: { ...this.checkoutShippingForm },
                items: this.cart.map(i => ({ ...i, img: i.img || i.image || this.getItemImage(i), image: i.image || i.img || this.getItemImage(i) })),
                holdStockExpiresAt: Date.now() + 15 * 60 * 1000,
                receiptUrl: null
            };

            // Đồng bộ sang Admin Lịch hẹn nếu có dịch vụ
            const serviceItems = this.cart.filter(item => item.isService);
            const todayStr = this.completedOrderDate || new Date().toLocaleDateString('vi-VN');
            const petShipFullAddr = this.hasPetShip ? ((this.petShipAddress.street || '') + ', ' + (this.petShipAddress.ward || '') + ', ' + (this.petShipAddress.district || '') + ', TP. Hồ Chí Minh') : null;
            serviceItems.forEach(serv => {
                this.appointments.unshift({
                    id: 'APT-' + Math.floor(1000 + Math.random() * 9000),
                    customerName: this.checkoutBookingContactName || this.checkoutShippingForm.name || (this.customerProfile ? this.customerProfile.name : 'Khách hàng'),
                    customerPhone: this.checkoutBookingContactPhone || this.checkoutShippingForm.phone || (this.customerProfile ? this.customerProfile.phone : ''),
                    petship_address: petShipFullAddr,
                    pet_ship_address: petShipFullAddr,
                    payment_method: this.paymentMethod,
                    petName: serv.selectedPet || (serv.bookingDetails ? serv.bookingDetails.petName : 'Bé cưng'),
                    petType: 'Thú cưng khách chọn',
                    serviceName: serv.name,
                    date: serv.bookingDate || (serv.bookingDetails ? serv.bookingDetails.date : todayStr),
                    time: serv.bookingTime || (serv.bookingDetails ? serv.bookingDetails.slot : '09:00'),
                    branch: 'Cơ sở Chính: 88 Nguyễn Thị Minh Khai, Q1, TPHCM',
                    status: 'Đã đặt hẹn',
                    notes: petShipFullAddr ? ('PetShip đón tại: ' + petShipFullAddr) : 'Khách tự đưa đón tại cơ sở 88 NTMK'
                });
            });

            this.currentPendingOrder = newOrder;
            this.customerOrdersEnhanced.unshift(newOrder);
            this.orders.unshift(newOrder);

            this.startOrderCountdown();
            this.webhookSuccessReceived = false;
            this.uploadedReceiptUrl = null;

            this.cart = [];
            this.cartStep = 4;
            window.scrollTo({ top: 0, behavior: 'smooth' });
        },

        // Webhook Simulator (Requirement 2.3)
        simulatePaymentWebhook() {
            if (!this.currentPendingOrder) return;
            if (this.orderCountdownTimer) clearInterval(this.orderCountdownTimer);

            const isDeposit = (this.currentPendingOrder.payment_type === 'hotel_deposit' || (this.currentPendingOrder.has_mixed_cart && this.currentPendingOrder.balance_due > 0));
            const finalStatus = isDeposit ? 'DEPOSIT_PAID' : 'PAID';
            const finalStatusText = isDeposit ? ('Đã cọc 50% (Còn thu: ' + this.formatCurrency(this.currentPendingOrder.balance_due) + ')') : 'Đã thanh toán 100%';

            this.currentPendingOrder.status = finalStatus;
            this.currentPendingOrder.statusText = finalStatusText;
            this.currentPendingOrder.badgeColor = 'bg-emerald-100 text-emerald-800 border-emerald-200';
            this.currentPendingOrder.paymentStatus = 'paid';

            this.deductStockPermanently(this.currentPendingOrder);
            this.webhookSuccessReceived = true;

            alert(`⚡ [WEBHOOK PAYMENT.SUCCESS]\nĐã nhận thông báo thanh toán ' + this.formatCurrency(this.currentPendingOrder.amount_paid) + ' cho đơn ' + this.currentPendingOrder.orderCode + '!
Trạng thái đơn: ' + finalStatus + ' | Đã trừ kho vĩnh viễn.`);
        },

        handleReceiptUpload(event) {
            const file = event.target.files && event.target.files[0];
            if (file) {
                const reader = new FileReader();
                reader.onload = (e) => {
                    this.uploadedReceiptUrl = e.target.result;
                    if (this.currentPendingOrder) {
                        this.currentPendingOrder.receiptUrl = this.uploadedReceiptUrl;
                    }
                    alert('📷 Đã tải lên biên lai chuyển khoản thành công! Bạn có thể nhấn "Duyệt đơn thủ công" để hoàn tất.');
                };
                reader.readAsDataURL(file);
            }
        },

        adminManualApprove() {
            if (!this.currentPendingOrder) return;
            this.simulatePaymentWebhook();
        },
        // 8. TÀI KHOẢN SAAS HELPERS
        saveAccountProfile() {
            alert('🎉 Đã lưu thông tin tài khoản cá nhân thành công!');
        },

        changePassword() {
            if (this.changePasswordForm.newPass !== this.changePasswordForm.confirm) {
                alert('Mật khẩu xác nhận không khớp!');
                return;
            }
            this.showChangePasswordModal = false;
            this.changePasswordForm = { current: '', newPass: '', confirm: '' };
            alert('🔒 Đã đổi mật khẩu tài khoản thành công!');
        },

// [Removed legacy duplicate address methods - unified modern implementation active below]

        
        // ========================================================
        // ADMIN METHODS & INTERACTION CONTROLLERS
        // ========================================================
        switchToAdmin() {
            this.currentRole = 'admin';
            this.activeAdminTab = 'dashboard';
            this.showToast('Đã chuyển sang Giao diện Quản trị viên (Admin Dashboard)');
            if (typeof this.$nextTick === 'function') {
                this.$nextTick(() => { this.renderAdminRevenueChart(); });
            } else {
                this.renderAdminRevenueChart();
            }
        },

        switchToCustomer() {
            this.currentRole = 'customer';
            this.showToast('Đã chuyển về Giao diện Khách hàng (Storefront)');
        },

        applyAdminDashboardTimeFilter(period) {
            this.adminDashboardTimeFilter = period;
            const labels = { today: 'Hôm nay', yesterday: 'Hôm qua', '7days': '7 ngày qua', month: 'Tháng này', custom: 'Tùy chỉnh ngày' };
            this.showToast('Đã cập nhật kỳ báo cáo: ' + (labels[period] || period));
            if (typeof this.$nextTick === 'function') {
                this.$nextTick(() => { this.renderAdminRevenueChart(); });
            } else {
                this.renderAdminRevenueChart();
            }
        },

        setDashboardChartMetric(metric) {
            this.dashboardChartMetric = metric;
            const labels = { revenue: 'Doanh thu', profit: 'Lợi nhuận', orders: 'Số lượng đơn hàng' };
            this.showToast('Xem biểu đồ theo: ' + (labels[metric] || metric));
            if (typeof this.$nextTick === 'function') {
                this.$nextTick(() => { this.renderAdminRevenueChart(); });
            } else {
                this.renderAdminRevenueChart();
            }
        },

        refreshAdminData() {
            this.showToast('Đang đồng bộ số liệu hệ thống thời gian thực...');
            setTimeout(() => {
                this.showToast('✅ Dữ liệu hệ thống đã được làm mới thành công!');
                this.renderAdminRevenueChart();
            }, 600);
        },

        exportAdminReport(type) {
            this.showToast('📄 Đang kết xuất báo cáo ' + type.toUpperCase() + '...');
            setTimeout(() => {
                alert('Tải xuống thành công báo cáo PetCare360_' + this.adminDashboardTimeFilter + '.' + (type === 'excel' ? 'xlsx' : 'pdf'));
            }, 800);
        },

        renderAdminRevenueChart() {
            const canvas = document.getElementById('adminRevenueMainChart');
            if (!canvas) return;

            if (window.adminRevenueChartInstance) {
                window.adminRevenueChartInstance.destroy();
                window.adminRevenueChartInstance = null;
            }

            const ctx = canvas.getContext('2d');
            const labels = ['T5/2026', 'T6/2026', 'T7/2026', 'T8/2026', 'T9/2026', 'T10/2026 (Nay)'];
            let datasets = [];

            if (this.dashboardChartMetric === 'revenue') {
                datasets = [
                    {
                        label: 'Doanh thu Sản phẩm E-Commerce (Triệu đ)',
                        data: [210, 245, 290, 340, 395, 485],
                        borderColor: '#2563eb',
                        backgroundColor: 'rgba(37, 99, 235, 0.12)',
                        fill: true,
                        tension: 0.38,
                        pointRadius: 5,
                        pointHoverRadius: 8
                    },
                    {
                        label: 'Doanh thu Dịch vụ Spa & Hotel (Triệu đ)',
                        data: [160, 190, 230, 280, 330, 420],
                        borderColor: '#0d9488',
                        backgroundColor: 'rgba(13, 148, 136, 0.12)',
                        fill: true,
                        tension: 0.38,
                        pointRadius: 5,
                        pointHoverRadius: 8
                    }
                ];
            } else if (this.dashboardChartMetric === 'profit') {
                datasets = [
                    {
                        label: 'Lợi nhuận gộp (Triệu đ)',
                        data: [125, 150, 185, 220, 260, 325],
                        borderColor: '#10b981',
                        backgroundColor: 'rgba(16, 185, 129, 0.15)',
                        fill: true,
                        tension: 0.38,
                        pointRadius: 6,
                        pointHoverRadius: 9
                    }
                ];
            } else {
                datasets = [
                    {
                        label: 'Số lượng đơn hàng thành công',
                        data: [520, 640, 780, 920, 1080, 1284],
                        borderColor: '#f59e0b',
                        backgroundColor: 'rgba(245, 158, 11, 0.15)',
                        fill: true,
                        tension: 0.38,
                        pointRadius: 6,
                        pointHoverRadius: 9
                    }
                ];
            }

            try {
                window.adminRevenueChartInstance = new Chart(ctx, {
                    type: 'line',
                    data: { labels: labels, datasets: datasets },
                    options: {
                        responsive: true,
                        maintainAspectRatio: false,
                        interaction: { mode: 'index', intersect: false },
                        plugins: {
                            legend: { position: 'top', labels: { boxWidth: 12, font: { family: 'Inter', size: 11, weight: 'bold' } } },
                            tooltip: {
                                padding: 10,
                                cornerRadius: 8,
                                callbacks: {
                                    label: function(context) {
                                        let val = context.parsed.y;
                                        return ' ' + context.dataset.label + ': ' + (context.chart.data.datasets.length === 1 && context.dataset.label.includes('đơn') ? (val + ' đơn') : (val + ' Triệu VNĐ'));
                                    }
                                }
                            }
                        },
                        scales: {
                            y: { grid: { color: '#f1f5f9' }, ticks: { font: { family: 'Inter', size: 11 } } },
                            x: { grid: { display: false }, ticks: { font: { family: 'Inter', size: 11 } } }
                        }
                    }
                });
            } catch (err) {
                console.warn('Chart render note:', err);
            }
        },

        // MODULE 2 METHODS: ORDERS
        openAdminOrderDetail(order) {
            this.selectedAdminOrderDetail = order;
            this.adminOrderDetailModalOpen = true;
        },

        updateAdminOrderStatus(param1, param2) {
            let order = this.selectedAdminOrderDetail;
            let newStatus = param1;
            if (typeof param1 === 'object' && param1 !== null) {
                order = param1;
                newStatus = param2;
            }
            if (!order) return;
            const labels = {
                'PENDING': 'Chờ xác nhận',
                'PROCESSING': 'Đang xử lý',
                'SHIPPED': 'Đang giao',
                'DELIVERED': 'Hoàn thành',
                'CANCELLED': 'Đã hủy'
            };
            order.status = newStatus;
            order.statusLabel = labels[newStatus] || newStatus;
            this.showToast('✅ Đã cập nhật trạng thái đơn ' + (order.orderId || order.id) + ' sang: ' + order.statusLabel);
        },

        getOrderStatusBadgeClass(status) {
            const s = (status || '').toUpperCase();
            if (s === 'DELIVERED' || s === 'COMPLETED') return 'bg-emerald-100 text-emerald-800 border border-emerald-200';
            if (s === 'SHIPPED' || s === 'DELIVERING') return 'bg-blue-100 text-blue-800 border border-blue-200';
            if (s === 'PROCESSING') return 'bg-amber-100 text-amber-800 border border-amber-200';
            if (s === 'CANCELLED') return 'bg-rose-100 text-rose-800 border border-rose-200';
            return 'bg-slate-100 text-slate-700 border border-slate-200';
        },

        getOrderStatusLabel(status) {
            const s = (status || '').toUpperCase();
            if (s === 'DELIVERED' || s === 'COMPLETED') return 'Hoàn thành';
            if (s === 'SHIPPED' || s === 'DELIVERING') return 'Đang giao';
            if (s === 'PROCESSING') return 'Đang xử lý';
            if (s === 'CANCELLED') return 'Đã hủy';
            return 'Chờ xác nhận';
        },

        exportOrdersData() {
            this.showToast('Đang xuất danh sách đơn hàng ra file Excel...');
            setTimeout(() => {
                alert('Tải xuống thành công file: Danh_Sach_Don_Hang_PetCare360.xlsx');
            }, 600);
        },

        // MODULE 3 METHODS: SERVICES
        openAdminServiceDetail(service) {
            this.selectedAdminServiceDetail = service;
            this.adminServiceDetailModalOpen = true;
        },

        confirmAdminServiceDeposit(srv) {
            let target = srv || this.selectedAdminServiceDetail;
            if (!target) return;
            target.status = 'deposited';
            target.statusLabel = 'Đã cọc';
            target.depositStatus = 'Đã cọc';
            this.showToast('✅ Đã xác nhận khách cọc thành công cho dịch vụ: ' + (target.serviceId || target.id));
        },

        assignServiceShipper(srv, shipperName) {
            if (!srv) return;
            srv.shipper = shipperName;
            this.showToast('🚗 Đã gán tài xế PetShip: ' + shipperName + ' cho mã ' + srv.id);
        },

        // MODULE 4 METHODS: INVENTORY
        toggleInventoryItemSelection(sku) {
            const idx = this.selectedInventorySKUs.indexOf(sku);
            if (idx > -1) {
                this.selectedInventorySKUs.splice(idx, 1);
            } else {
                this.selectedInventorySKUs.push(sku);
            }
        },

        toggleAllInventorySelection() {
            if (this.selectedInventorySKUs.length === this.inventoryItems.length) {
                this.selectedInventorySKUs = [];
            } else {
                this.selectedInventorySKUs = this.inventoryItems.map(i => i.sku);
            }
        },

        openRestockModal(item) {
            if (item) {
                this.restockForm.sku = item.sku;
                this.restockForm.productId = item.sku;
                this.restockForm.unitPrice = item.buyPrice;
            } else if (this.inventoryItems && this.inventoryItems.length > 0) {
                this.restockForm.sku = this.inventoryItems[0].sku;
                this.restockForm.productId = this.inventoryItems[0].sku;
                this.restockForm.unitPrice = this.inventoryItems[0].buyPrice;
            }
            this.adminRestockModalOpen = true;
        },

        submitRestockForm() {
            const sku = this.restockForm.sku || this.restockForm.productId;
            const qty = Number(this.restockForm.quantity || this.restockForm.qty || 0);
            if (!sku || qty <= 0) {
                this.showToast('⚠️ Vui lòng chọn sản phẩm và nhập số lượng hợp lệ!');
                return;
            }
            const found = this.inventoryItems.find(i => i.sku === sku);
            if (found) {
                found.stock += qty;
                if (found.stock > 10) {
                    found.status = 'Còn hàng';
                    found.statusLabel = 'Còn hàng';
                }
            }
            this.adminRestockModalOpen = false;
            this.showToast('🎉 Đã tạo phiếu nhập kho và bổ sung ' + qty + ' sản phẩm vào hệ thống!');
        },

        // MODULE 5 METHODS: HOTEL
                getRoomCardClass(status) {
            const s = (status || '').toLowerCase();
            if (s === 'occupied') return 'bg-sky-50 border-sky-400 text-sky-950 shadow-sm';
            if (s === 'reserved' || s === 'deposit') return 'bg-amber-50 border-amber-300 text-amber-950';
            if (s === 'cleaning') return 'bg-purple-50 border-purple-300 text-purple-950';
            return 'bg-emerald-50/60 border-emerald-300 text-emerald-950 hover:border-emerald-400';
        },

        getRoomBadgeClass(status) {
            const s = (status || '').toLowerCase();
            if (s === 'occupied') return 'bg-sky-600 text-white';
            if (s === 'reserved' || s === 'deposit') return 'bg-amber-600 text-white';
            if (s === 'cleaning') return 'bg-purple-600 text-white';
            return 'bg-emerald-600 text-white';
        },

        getRoomStatusText(status) {
            const s = (status || '').toLowerCase();
            if (s === 'occupied') return 'Đang sử dụng';
            if (s === 'reserved' || s === 'deposit') return 'Đã cọc';
            if (s === 'cleaning') return 'Đang dọn';
            return 'Phòng trống';
        },

        selectQueueForAssignment(item) {
            if (!item) return;
            const code = item.serviceId || item.serviceCode;
            if (this.selectedQueueForAssignment && (this.selectedQueueForAssignment.serviceId === code || this.selectedQueueForAssignment.serviceCode === code)) {
                this.selectedQueueForAssignment = null;
                this.selectedQueueServiceCode = null;
            } else {
                this.selectedQueueForAssignment = item;
                this.selectedQueueServiceCode = code;
                this.showToast('Đã chọn mã ' + code + '. Vui lòng click vào một PHÒNG TRỐNG trên sơ đồ để gán!');
            }
        },

        handleRoomClick(room) {
            if (!room) return;
            if (this.selectedQueueForAssignment || this.selectedQueueServiceCode) {
                const isAvailable = (room.status === 'available' || room.status === 'empty');
                if (!isAvailable) {
                    this.showToast('⚠️ Phòng ' + room.id + ' không trống. Vui lòng chọn một phòng trống (màu xanh)!');
                    return;
                }
                const qItem = this.selectedQueueForAssignment || this.hotelDepositQueue.find(q => (q.serviceId === this.selectedQueueServiceCode || q.serviceCode === this.selectedQueueServiceCode));
                const code = qItem ? (qItem.serviceId || qItem.serviceCode) : this.selectedQueueServiceCode;
                room.status = 'occupied';
                room.serviceId = code;
                room.serviceCode = code;
                room.petName = qItem ? qItem.petName : 'Bé cưng';
                room.customerName = qItem ? (qItem.customerName || qItem.owner) : 'Khách hàng';
                room.guestName = room.customerName;
                
                // Remove from queue
                this.hotelDepositQueue = this.hotelDepositQueue.filter(q => (q.serviceId !== code && q.serviceCode !== code));
                this.selectedQueueForAssignment = null;
                this.selectedQueueServiceCode = null;
                this.showToast('🎉 Đã gán thành công đơn ' + code + ' vào phòng ' + room.id + '!');
                return;
            }

            // Normal room click: toggle status
            const statusCycle = { available: 'reserved', reserved: 'occupied', occupied: 'cleaning', cleaning: 'available', empty: 'reserved', deposit: 'occupied' };
            const next = statusCycle[room.status] || 'available';
            room.status = next;
            if (next === 'available' || next === 'empty') {
                room.serviceId = null;
                room.serviceCode = null;
            }
            this.showToast('Phòng ' + room.id + ' chuyển sang: ' + this.getRoomStatusText(room.status));
        },

        // MODULE 6 METHODS: STAFF
                isStaffWorkingDay(st, day) {
            if (!st) return false;
            if (st.weeklySchedule && Array.isArray(st.weeklySchedule)) {
                return st.weeklySchedule.includes(day);
            }
            if (st.schedule && typeof st.schedule === 'object') {
                return Boolean(st.schedule[day]);
            }
            return false;
        },

        toggleStaffDay(staff, day) {
            if (!staff) return;
            if (!staff.weeklySchedule || !Array.isArray(staff.weeklySchedule)) {
                staff.weeklySchedule = staff.schedule ? Object.keys(staff.schedule).filter(k => staff.schedule[k]) : [];
            }
            const idx = staff.weeklySchedule.indexOf(day);
            if (idx !== -1) {
                staff.weeklySchedule.splice(idx, 1);
            } else {
                staff.weeklySchedule.push(day);
            }
            if (staff.schedule) {
                staff.schedule[day] = !staff.schedule[day];
            }
            this.showToast('Đã cập nhật lịch làm việc thành công');
        },

        updateStaffShift(staff, newShift) {
            if (!staff) return;
            staff.shift = newShift;
            this.showToast('Đã cập nhật lịch làm việc thành công');
        },

        openStaffProfile(staff) {
            this.selectedStaffProfile = staff;
            this.adminStaffProfileModalOpen = true;
        },

        // MODULE 7 METHODS: CUSTOMERS
        openCustomerHistory(cust) {
            this.selectedCustomerTransactions = cust;
            this.customerTransactionModalOpen = true;
        },

        openCustomerChat(cust) {
            this.selectedCustomerChat = cust;
            this.customerChatDrawerOpen = true;
        },

        sendAdminCustomerChat() {
            if (!this.adminCustomerChatInput.trim()) return;
            this.showToast('Đã gửi tin nhắn đến khách hàng ' + (this.selectedCustomerChat ? this.selectedCustomerChat.name : ''));
            this.adminCustomerChatInput = '';
        },

        // MODULE 8 METHODS: PET PROFILES
        openPetHealthBook(pet) {
            this.selectedPetHealthBook = pet;
            this.adminPetHealthBookModalOpen = true;
        },

        // MODULE 9 METHODS: PETSHIP
        openPetShipControl(srv) {
            this.selectedPetShipControl = srv;
            this.adminPetShipControlModalOpen = true;
        },

        openPetShipSos(srv) {
            this.selectedPetShipControl = srv;
            this.adminPetShipSosModalOpen = true;
        },

        submitPetShipSos() {
            this.adminPetShipSosModalOpen = false;
            this.showToast('⚠️ Đã ghi nhận báo cáo sự cố PetShip và cập nhật phụ phí ' + this.formatCurrency(this.petShipSosForm.surcharge));
        },

        // Top 4 Sản phẩm bán chạy cho Trang chủ (limit=4, sort theo order_count / sold)
        get homeBestSellers() {
            if (!this.products || this.products.length === 0) return (this.fallbackRelatedProducts || []).slice(0, 4);
            return [...this.products].sort((a, b) => (b.order_count || b.sold || 0) - (a.order_count || a.sold || 0)).slice(0, 4);
        },

        // Top 4 Bài viết PetShare360 cho Trang chủ (limit=4, sort theo view)
        get topPetShareArticles() {
            if (!this.articles || this.articles.length === 0) return [];
            return [...this.articles].sort((a, b) => (b.views || 0) - (a.views || 0)).slice(0, 4);
        },

        // Wards dropdown cho AddressModal TP.HCM (Defensive check against undefined)
        get addressModalWards() {
            if (!this.vnProvinces || !Array.isArray(this.vnProvinces) || this.vnProvinces.length === 0) return [];
            const prov = this.vnProvinces[0];
            if (!prov || !Array.isArray(prov.districts)) return [];
            const targetDistName = (this.addressForm && this.addressForm.district) ? this.addressForm.district : (prov.districts[0] ? prov.districts[0].name : '');
            const dist = prov.districts.find(d => d && d.name === targetDistName);
            return (dist && Array.isArray(dist.wards)) ? dist.wards : [];
        },

        toggleHomeFaq(idx) {
            this.homeFaqActiveIndex = this.homeFaqActiveIndex === idx ? -1 : idx;
        },

        // --- PET PROFILE METHODS ---
        openAddPetModal() {
            this.editingPet = null;
            this.petForm = {
                id: null,
                name: '',
                species: 'Chó',
                breed: '',
                gender: 'Đực',
                neutered: false,
                weight: '',
                notes: '',
                avatar: 'https://images.unsplash.com/photo-1543466835-00a7907e9de1?auto=format&fit=crop&w=150&q=80'
            };
            this.petFormErrors = { name: '', weight: '' };
            this.showPetModal = true;
        },

        openEditPetModal(pet) {
            this.editingPet = pet;
            this.petForm = {
                id: pet.id,
                name: pet.name || '',
                species: pet.species || pet.type || 'Chó',
                breed: pet.breed || '',
                gender: pet.gender || 'Đực',
                neutered: !!pet.neutered,
                weight: pet.weight || '',
                notes: pet.notes || pet.allergies || pet.habits || '',
                avatar: pet.avatar || pet.image || 'https://images.unsplash.com/photo-1543466835-00a7907e9de1?auto=format&fit=crop&w=150&q=80'
            };
            this.petFormErrors = { name: '', weight: '' };
            this.showPetModal = true;
        },

        handlePetAvatarUpload(event) {
            const file = event.target.files && event.target.files[0];
            if (!file) return;
            const reader = new FileReader();
            reader.onload = (e) => {
                this.petForm.avatar = e.target.result;
            };
            reader.readAsDataURL(file);
        },

        savePetForm() {
            this.petFormErrors = { name: '', weight: '' };
            let hasErr = false;

            if (!this.petForm.name || !this.petForm.name.trim()) {
                this.petFormErrors.name = 'Vui lòng nhập tên thú cưng (bắt buộc)';
                hasErr = true;
            }

            const w = parseFloat(this.petForm.weight);
            if (isNaN(w) || w <= 0) {
                this.petFormErrors.weight = 'Cân nặng hiện tại là bắt buộc (phải lớn hơn 0 kg)';
                hasErr = true;
            }

            if (hasErr) return;

            const petData = {
                id: this.editingPet ? this.editingPet.id : Date.now(),
                name: this.petForm.name.trim(),
                species: this.petForm.species,
                type: this.petForm.species,
                breed: this.petForm.breed.trim() || 'Chưa rõ giống',
                gender: this.petForm.gender,
                neutered: this.petForm.neutered,
                weight: String(this.petForm.weight),
                notes: this.petForm.notes.trim(),
                allergies: this.petForm.notes.trim(),
                avatar: this.petForm.avatar,
                image: this.petForm.avatar
            };

            if (!this.customerProfile.pets) {
                this.customerProfile.pets = [...(this.pets || [])];
            }

            if (this.editingPet) {
                const idx = this.customerProfile.pets.findIndex(p => p.id === this.editingPet.id);
                if (idx > -1) this.customerProfile.pets[idx] = { ...this.customerProfile.pets[idx], ...petData };
                const pIdx = this.pets.findIndex(p => p.id === this.editingPet.id);
                if (pIdx > -1) this.pets[pIdx] = { ...this.pets[pIdx], ...petData };
            } else {
                this.customerProfile.pets.push(petData);
                this.pets.push(petData);
            }

            this.showPetModal = false;
            this.showToast('Đã lưu hồ sơ thú cưng thành công!');
        },

        deletePet(id) {
            if (confirm('Bạn có chắc chắn muốn xóa hồ sơ thú cưng này?')) {
                if (this.customerProfile.pets) {
                    this.customerProfile.pets = this.customerProfile.pets.filter(p => p.id !== id);
                }
                this.pets = this.pets.filter(p => p.id !== id);
                this.showToast('Đã xóa hồ sơ thú cưng thành công!');
            }
        },

        // --- ADDRESS BOOK METHODS ---
        openAddAddressModal() {
            this.editingAddress = null;
            this.addressForm = {
                id: null,
                name: this.customerProfile.name || 'Nguyễn Phương Thảo',
                phone: this.customerProfile.phone || '0988 123 456',
                street: '',
                city: 'TP. Hồ Chí Minh',
                district: 'Quận 1',
                ward: 'Phường Bến Nghé',
                isDefault: false
            };
            this.addressFormErrors = { name: '', phone: '', street: '' };
            this.showAddressModal = true;
        },

        openEditAddressModal(addr) {
            this.editingAddress = addr;
            let street = addr.street || addr.fullAddress || '';
            let district = addr.district || 'Quận 1';
            let ward = addr.ward || 'Phường Bến Nghé';

            this.addressForm = {
                id: addr.id,
                name: addr.name || addr.receiver || '',
                phone: addr.phone || '',
                street: street,
                city: 'TP. Hồ Chí Minh',
                district: district,
                ward: ward,
                isDefault: !!addr.isDefault
            };
            this.addressFormErrors = { name: '', phone: '', street: '' };
            this.showAddressModal = true;
        },

        onAddressModalDistrictChange() {
            if (this.vnProvinces && Array.isArray(this.vnProvinces) && this.vnProvinces[0] && Array.isArray(this.vnProvinces[0].districts)) {
                const targetDistName = (this.addressForm && this.addressForm.district) ? this.addressForm.district : '';
                const dist = this.vnProvinces[0].districts.find(d => d && d.name === targetDistName);
                if (dist && Array.isArray(dist.wards) && dist.wards.length > 0) {
                    if (this.addressForm) {
                        this.addressForm.ward = dist.wards[0];
                    }
                }
            }
        },

        saveAddressForm() {
            this.addressFormErrors = { name: '', phone: '', street: '' };
            let hasErr = false;

            if (!this.addressForm.name || !this.addressForm.name.trim()) {
                this.addressFormErrors.name = 'Vui lòng nhập họ và tên người nhận';
                hasErr = true;
            }

            const cleanPhone = (this.addressForm.phone || '').trim().replace(/\s/g, '');
            if (!cleanPhone || cleanPhone.length < 9) {
                this.addressFormErrors.phone = 'Vui lòng nhập số điện thoại hợp lệ';
                hasErr = true;
            }

            if (!this.addressForm.street || !this.addressForm.street.trim()) {
                this.addressFormErrors.street = 'Vui lòng nhập địa chỉ chi tiết (Số nhà, tên đường)';
                hasErr = true;
            }

            if (hasErr) return;

            const fullAddr = `${this.addressForm.street.trim()}, ${this.addressForm.ward}, ${this.addressForm.district}, TP. Hồ Chí Minh`;
            const addrObj = {
                id: this.editingAddress ? this.editingAddress.id : Date.now(),
                name: this.addressForm.name.trim(),
                receiver: this.addressForm.name.trim(),
                phone: this.addressForm.phone.trim(),
                street: this.addressForm.street.trim(),
                city: 'TP. Hồ Chí Minh',
                district: this.addressForm.district,
                ward: this.addressForm.ward,
                fullAddress: fullAddr,
                isDefault: this.addressForm.isDefault
            };

            if (!this.addresses) this.addresses = [];

            if (this.addressForm.isDefault) {
                this.addresses.forEach(a => a.isDefault = false);
            }

            if (this.editingAddress) {
                const idx = this.addresses.findIndex(a => a.id === this.editingAddress.id);
                if (idx > -1) this.addresses[idx] = { ...this.addresses[idx], ...addrObj };
            } else {
                if (this.addresses.length === 0) addrObj.isDefault = true;
                this.addresses.push(addrObj);
            }

            this.shippingAddresses = [...this.addresses];
            this.showAddressModal = false;
            this.showToast('Đã lưu địa chỉ giao hàng thành công!');
        },

        deleteAddress(id) {
            if (confirm('Bạn có chắc chắn muốn xóa địa chỉ này?')) {
                this.addresses = this.addresses.filter(a => a.id !== id);
                this.shippingAddresses = [...this.addresses];
                this.showToast('Đã xóa địa chỉ thành công!');
            }
        },

        setDefaultAddress(id) {
            this.addresses.forEach(a => a.isDefault = (a.id === id));
            this.shippingAddresses = [...this.addresses];
            this.showToast('Đã đặt làm địa chỉ mặc định!');
        },

        // --- PETCAM360 METHODS (SIMULATION MOCK FLOW THEO YÊU CẦU 5) ---
        openPetCamModal(roomCode = 'HT-VIP-01') {
            this.showPetCamModal = true;
            this.isPetCamModalOpen = true;
            this.petCamRoomInput = roomCode || 'HT-VIP-01';
            this.petCamError = '';
            this.isConnecting = false;
            this.isStreaming = false;
        },

        closePetCamModal() {
            this.showPetCamModal = false;
            this.isPetCamModalOpen = false;
            this.isConnecting = false;
            this.isStreaming = false;
        },

        connectPetCam() {
            const code = (this.petCamRoomInput || '').trim().toUpperCase();
            if (!code) {
                this.petCamError = 'Vui lòng nhập mã phòng Hotel của bé cưng!';
                return;
            }
            this.petCamError = '';
            this.isConnecting = true;
            this.isStreaming = false;
            
            // Simulation: 1.5s loading spinner then switch to live streaming
            setTimeout(() => {
                this.isConnecting = false;
                this.isStreaming = true;
                this.showToast('Kết nối Camera phòng ' + code + ' thành công! Đang phát trực tiếp.');
            }, 1500);
        },

        disconnectPetCam() {
            this.isStreaming = false;
            this.isConnecting = false;
            this.showToast('Đã ngắt kết nối Camera phòng ' + (this.petCamRoomInput || 'HT-VIP-01'));
        },

        // Helper Auto-Pricing Dịch vụ theo cân nặng bé pet
        getGroomingSpaPrice() {
            const row = (this.groomingPriceList && this.groomingPriceList.find(r => r.weight === this.currentPetGroomingTier)) || (this.groomingPriceList ? this.groomingPriceList[2] : { spa: 380000 });
            return row ? row.spa : 380000;
        },
        getGroomingCutPrice() {
            const row = (this.groomingPriceList && this.groomingPriceList.find(r => r.weight === this.currentPetGroomingTier)) || (this.groomingPriceList ? this.groomingPriceList[2] : { grooming: 590000 });
            return row ? row.grooming : 590000;
        },
        getGroomingShavePrice() {
            const row = (this.groomingPriceList && this.groomingPriceList.find(r => r.weight === this.currentPetGroomingTier)) || (this.groomingPriceList ? this.groomingPriceList[2] : { shave: 500000 });
            return row ? row.shave : 500000;
        },
        selectGroomingPackage(pkgType) {
            if (pkgType === 'spa') {
                this.groomingIncludeSpa = true;
                this.groomingCutType = 'none';
            } else if (pkgType === 'grooming') {
                this.groomingIncludeSpa = true;
                this.groomingCutType = 'grooming';
            } else if (pkgType === 'shave') {
                this.groomingIncludeSpa = true;
                this.groomingCutType = 'shave';
            }
            this.recalcGroomingService();
        },
        selectHotelPackage(type) {
            this.hotelServiceType = type;
            const w = this.petBookingDetail.weight || 5;
            const baseOvernight = this.getPetHotelPriceByWeight(w);
            const price = (type === 'daycare') ? Math.round(baseOvernight * 0.6) : baseOvernight;
            this.baseServicePrice = price;
            this.selectedBaseService = {
                id: 'hotel_' + type + '_' + this.currentPetHotelTier,
                name: (type === 'daycare') 
                    ? 'Khách Sạn Thú Cưng: Bán Trú Daycare Trong Ngày (' + this.currentPetHotelTier + ')'
                    : 'Khách Sạn Thú Cưng: Lưu Trú Qua Đêm 5 Sao 24h (' + this.currentPetHotelTier + ')',
                category: 'hotel',
                type: type,
                weightTier: this.currentPetHotelTier,
                price: price,
                duration: (type === 'daycare') ? 'Bán trú 08:00 - 18:00' : 'Lưu trú qua đêm 24h'
            };
            this.serviceBookingForm.serviceName = this.selectedBaseService.name;
        },

        togglePetCamAngle() {
            this.petCamAngle = (this.petCamAngle + 90) % 360;
            this.showToast('Đã xoay góc camera 360° sang hướng ' + this.petCamAngle + '°');
        },

        togglePetCamMic() {
            this.petCamMicActive = !this.petCamMicActive;
            this.showToast(this.petCamMicActive ? 'Đã bật Mic đàm thoại 2 chiều!' : 'Đã tắt Mic đàm thoại');
        },

        snapPetCamPhoto() {
            this.showToast('📸 Đã chụp và lưu ảnh bé cưng về máy!');
        },


        // ========================================================
        // UPGRADES: CHECKOUT VALIDATION, ADMIN ORDERS, SERVICES, INVENTORY, PETSHIP, CUSTOMER & STAFF
        // ========================================================
        showIncompleteProfileModal: false,
        get checkoutValidationInfo() {
            const hasProfile = Boolean(this.customerProfile && this.customerProfile.name && this.customerProfile.name.trim() && this.customerProfile.phone && this.customerProfile.phone.trim());
            const hasPets = Boolean((this.pets && this.pets.length > 0) || (this.userPets && this.userPets.length > 0) || (this.myPets && this.myPets.length > 0));
            const hasAddress = Boolean((this.addresses && this.addresses.length > 0) || (this.savedAddresses && this.savedAddresses.length > 0));
            return {
                hasProfile,
                hasPets,
                hasAddress,
                isComplete: hasProfile && hasPets && hasAddress
            };
        },
        proceedToCheckout() {
            if (!this.cart || this.cart.length === 0) {
                alert('⚠️ Giỏ hàng của bạn đang trống! Vui lòng chọn sản phẩm hoặc dịch vụ.');
                return;
            }

            const val = this.checkoutValidationInfo;
            if (!val.isComplete) {
                this.showIncompleteProfileModal = true;
                return;
            }

            // Gọi logic chuẩn bị checkout và đồng bộ dữ liệu giao hàng
            this.checkAndOpenCheckout();
            this.activeCustomerTab = 'cart';
            this.cartStep = 2;
            window.location.hash = '#checkout';
            window.scrollTo({ top: 0, behavior: 'smooth' });
        },

        // ADMIN ORDER FILTERS & CSV EXPORT
        adminOrderSearchQuery: '',
        adminOrderStatusFilter: 'ALL',
        adminOrderTimeRangeFilter: 'ALL',
        showOrderFilterDropdown: false,
        get filteredAdminOrders() {
            let list = this.adminRecentOrders || [];
            if (this.adminOrderSearchQuery && this.adminOrderSearchQuery.trim()) {
                const q = this.adminOrderSearchQuery.trim().toLowerCase();
                list = list.filter(o => 
                    (o.orderId && o.orderId.toLowerCase().includes(q)) ||
                    (o.customerName && o.customerName.toLowerCase().includes(q)) ||
                    (o.customerPhone && o.customerPhone.toLowerCase().includes(q))
                );
            }
            if (this.adminOrderStatusFilter && this.adminOrderStatusFilter !== 'ALL') {
                const sf = this.adminOrderStatusFilter.toLowerCase();
                list = list.filter(o => {
                    const st = (o.statusText || o.status || '').toLowerCase();
                    if (sf === 'chờ xác nhận' || sf === 'pending') return st.includes('chờ') || st.includes('pending');
                    if (sf === 'đang xử lý' || sf === 'processing') return st.includes('xử lý') || st.includes('processing');
                    if (sf === 'đang giao' || sf === 'shipped') return st.includes('giao') || st.includes('shipped');
                    if (sf === 'hoàn thành' || sf === 'delivered') return st.includes('hoàn thành') || st.includes('delivered');
                    if (sf === 'đã hủy' || sf === 'cancelled') return st.includes('hủy') || st.includes('cancelled');
                    return st.includes(sf);
                });
            }
            return list;
        },
        exportOrdersToCSV() {
            const orders = this.filteredAdminOrders;
            const headers = ['Mã đơn hàng', 'Thời gian đặt', 'Khách hàng', 'Số điện thoại', 'Địa chỉ', 'Phương thức TT', 'Tổng tiền (VNĐ)', 'Trạng thái'];
            const rows = orders.map(o => [
                o.orderId || '',
                o.orderTime || o.orderDate || o.date || '29/10/2026 - 14:30',
                o.customerName || '',
                o.customerPhone || '',
                `"${(o.address || '').replace(/"/g, '""')}"`,
                o.paymentMethod || 'COD',
                o.total || 0,
                o.statusText || o.status || 'Chờ xác nhận'
            ]);
            const NL = String.fromCharCode(10);
            const csvContent = String.fromCharCode(0xFEFF) + headers.join(',') + NL + rows.map(e => e.join(',')).join(NL);
            const blob = new Blob([csvContent], { type: 'text/csv;charset=utf-8;' });
            const link = document.createElement('a');
            const url = URL.createObjectURL(blob);
            link.setAttribute('href', url);
            link.setAttribute('download', 'Danh_Sach_Don_Hang_PetCare360.csv');
            document.body.appendChild(link);
            link.click();
            document.body.removeChild(link);
            this.showToast('✅ Đã xuất dữ liệu đơn hàng ra file CSV thành công!');
        },

        // ADMIN SERVICE SEARCH & FILTERS & MODAL ACTIONS
        adminServiceSearchQuery: '',
        adminServiceCategoryFilter: 'ALL',
        get filteredAdminServicesList() {
            let list = this.adminServicesList || [];
            if (this.adminServiceSearchQuery && this.adminServiceSearchQuery.trim()) {
                const q = this.adminServiceSearchQuery.trim().toLowerCase();
                list = list.filter(s => 
                    (s.serviceId && s.serviceId.toLowerCase().includes(q)) ||
                    (s.customerName && s.customerName.toLowerCase().includes(q)) ||
                    (s.phone && s.phone.toLowerCase().includes(q)) ||
                    (s.customerPhone && s.customerPhone.toLowerCase().includes(q)) ||
                    (s.petName && s.petName.toLowerCase().includes(q))
                );
            }
            if (this.adminServiceCategoryFilter && this.adminServiceCategoryFilter !== 'ALL') {
                const f = this.adminServiceCategoryFilter.toUpperCase();
                list = list.filter(s => (s.servicePackage || '').toUpperCase().includes(f));
            }
            return list;
        },
        getAvailableHotelRooms() {
            const d = (this.dogRooms || []).filter(r => r.status === 'available' || r.status === 'empty').map(r => ({ id: r.id, type: 'dog' }));
            const c = (this.catRooms || []).filter(r => r.status === 'available' || r.status === 'empty').map(r => ({ id: r.id, type: 'cat' }));
            return [...d, ...c];
        },
        assignRoomToService(srv, roomId) {
            if (!srv || !roomId) return;
            const allRooms = [...(this.dogRooms || []), ...(this.catRooms || [])];
            const room = allRooms.find(r => r.id === roomId);
            if (room) {
                room.status = 'occupied';
                room.serviceId = srv.serviceId;
                room.serviceCode = srv.serviceId;
                room.petName = srv.petName;
                room.customerName = srv.customerName;
                room.guestName = srv.customerName;
                srv.assignedRoom = roomId;
                this.showToast('✅ Đã gán thành công bé ' + srv.petName + ' vào phòng ' + roomId + '!');
            }
        },
        markAdminServiceUnpaid(srv) {
            if (!srv) return;
            srv.depositStatus = 'Chưa cọc';
            srv.status = 'Chưa cọc';
            this.showToast('⚠️ Đã chuyển trạng thái dịch vụ ' + srv.serviceId + ' thành "Chưa cọc"');
        },

        // ADMIN INVENTORY MANAGEMENT CRUD & SEARCH
        adminInventorySearchQuery: '',
        adminInventoryCategoryFilter: 'ALL',
        adminAddProductModalOpen: false,
        adminEditProductModalOpen: false,
        editingProduct: null,
        newProductForm: {
            sku: '',
            name: '',
            category: 'Dùng để bán',
            buyPrice: 100000,
            sellPrice: 150000,
            stock: 20,
            unit: 'gói'
        },
        editingProductForm: {
            name: '',
            buyPrice: 0,
            sellPrice: 0,
            unit: ''
        },
        get filteredInventoryItems() {
            let list = this.inventoryItems || [];
            if (this.adminInventorySearchQuery && this.adminInventorySearchQuery.trim()) {
                const q = this.adminInventorySearchQuery.trim().toLowerCase();
                list = list.filter(i => 
                    (i.sku && i.sku.toLowerCase().includes(q)) ||
                    (i.name && i.name.toLowerCase().includes(q))
                );
            }
            if (this.adminInventoryCategoryFilter && this.adminInventoryCategoryFilter !== 'ALL') {
                if (this.adminInventoryCategoryFilter === 'SELL') {
                    list = list.filter(i => i.category === 'Dùng để bán');
                } else if (this.adminInventoryCategoryFilter === 'FACILITY') {
                    list = list.filter(i => i.category === 'Dùng cho cơ sở');
                }
            }
            return list;
        },
        openAddProductModal() {
            this.newProductForm = {
                sku: 'SKU-SP-' + Math.floor(10 + Math.random() * 90),
                name: '',
                category: 'Dùng để bán',
                buyPrice: 120000,
                sellPrice: 180000,
                stock: 25,
                unit: 'gói'
            };
            this.adminAddProductModalOpen = true;
        },
        submitAddProductForm() {
            if (!this.newProductForm.name) return;
            const stockQty = Number(this.newProductForm.stock) || 0;
            const newItem = {
                id: Date.now(),
                sku: this.newProductForm.sku || ('SKU-' + Date.now()),
                name: this.newProductForm.name,
                image: 'https://images.unsplash.com/photo-1589924691995-400dc9ecc119?w=150',
                img: 'https://images.unsplash.com/photo-1589924691995-400dc9ecc119?w=150',
                category: this.newProductForm.category,
                catType: this.newProductForm.category === 'Dùng để bán' ? 'sale' : 'facility',
                buyPrice: Number(this.newProductForm.buyPrice) || 0,
                sellPrice: Number(this.newProductForm.sellPrice) || 0,
                stock: stockQty,
                stock_quantity: stockQty,
                unit: this.newProductForm.unit || 'gói',
                status: stockQty <= 0 ? 'out_of_stock' : (stockQty < 10 ? 'low_stock' : 'in_stock'),
                statusLabel: stockQty <= 0 ? 'Hết hàng' : (stockQty < 10 ? 'Sắp hết' : 'Còn hàng')
            };
            this.inventoryItems.unshift(newItem);
            this.adminAddProductModalOpen = false;
            this.showToast('✅ Đã thêm sản phẩm ' + newItem.name + ' vào kho hàng!');
        },
        openEditProductModal(item) {
            if (!item) return;
            this.editingProduct = item;
            this.editingProductForm = {
                name: item.name,
                buyPrice: item.buyPrice || 0,
                sellPrice: item.sellPrice || 0,
                unit: item.unit || 'sản phẩm'
            };
            this.adminEditProductModalOpen = true;
        },
        submitEditProductForm() {
            if (!this.editingProduct) return;
            this.editingProduct.name = this.editingProductForm.name;
            this.editingProduct.buyPrice = Number(this.editingProductForm.buyPrice) || 0;
            this.editingProduct.sellPrice = Number(this.editingProductForm.sellPrice) || 0;
            this.editingProduct.unit = this.editingProductForm.unit;
            this.adminEditProductModalOpen = false;
            this.showToast('✅ Đã cập nhật sản phẩm ' + this.editingProduct.sku + ' thành công!');
        },
        deleteInventoryProduct(item) {
            if (!item) return;
            if (confirm('Bạn có chắc chắn muốn xóa sản phẩm "' + item.name + '" (' + item.sku + ') khỏi kho hàng?')) {
                this.inventoryItems = this.inventoryItems.filter(i => i.sku !== item.sku);
                this.showToast('🗑️ Đã xóa sản phẩm khỏi kho hàng!');
            }
        },

        // PETSHIP STATUS UPDATES & FILE UPLOAD HANDLERS
        petShipStep1Photo: null,
        petShipStep3Photo: null,
        updatePetShipPhysicalStatus(ord, status) {
            if (!ord) return;
            ord.shippingStatus = status;
            this.showToast('📦 Đã cập nhật trạng thái đơn ' + ord.orderId + ' thành: ' + status);
        },
        updatePetShipServiceStatus(srv, status) {
            if (!srv) return;
            srv.shippingStatus = status;
            this.showToast('🚗 Đã cập nhật đưa đón bé ' + srv.serviceId + ' thành: ' + status);
        },
        uploadPetShipPhoto(event, phase) {
            const file = event.target.files && event.target.files[0];
            if (file) {
                const reader = new FileReader();
                reader.onload = (e) => {
                    if (phase === 'step1') {
                        this.petShipStep1Photo = e.target.result;
                        this.showToast('📷 Đã tải ảnh kiểm tra sức khỏe ban đầu thành công!');
                    } else if (phase === 'step3') {
                        this.petShipStep3Photo = e.target.result;
                        this.showToast('📷 Đã tải ảnh bằng chứng giao pet (POD) thành công!');
                    }
                };
                reader.readAsDataURL(file);
            }
        },

        // CUSTOMER COMPREHENSIVE MODAL & SPENT LOGIC
        adminCustomerModalTab: 'contact',
        getCustomerTotalSpent(cust) {
            if (!cust) return 0;
            if (cust.totalSpend) return cust.totalSpend;
            if (cust.transactions && Array.isArray(cust.transactions)) {
                return cust.transactions.reduce((acc, t) => acc + (Number(t.amount) || 0), 0);
            }
            return 2850000;
        },
        openComprehensiveCustomerModal(cust) {
            this.selectedCustomerTransactions = cust;
            this.adminCustomerModalTab = 'contact';
            this.customerTransactionModalOpen = true;
        },
        get filteredAdminCustomersList() {
            let list = this.adminCustomersList || [];
            if (this.adminCustomerSearch && this.adminCustomerSearch.trim()) {
                const q = this.adminCustomerSearch.trim().toLowerCase();
                list = list.filter(c => 
                    (c.name && c.name.toLowerCase().includes(q)) ||
                    (c.phone && c.phone.toLowerCase().includes(q)) ||
                    (c.customerId && c.customerId.toLowerCase().includes(q)) ||
                    (c.id && (c.id + '').toLowerCase().includes(q))
                );
            }
            if (this.customerTierFilter && this.customerTierFilter !== 'all') {
                const tf = this.customerTierFilter.toLowerCase();
                list = list.filter(c => {
                    const m = ((c.membership || c.tier || c.tierLabel || '') + '').toLowerCase();
                    return m.includes(tf);
                });
            }
            return list;
        },

        // STAFF MANAGEMENT CRUD
        adminStaffModalOpen: false,
        isEditingStaff: false,
        staffForm: {
            staffId: '',
            name: '',
            phone: '',
            role: 'Chuyên gia chăm sóc',
            shift: '8h-12h',
            degree: ''
        },
        openAddStaffModal() {
            this.isEditingStaff = false;
            this.staffForm = {
                staffId: 'PetStaff000' + (this.staffList.length + 1),
                name: '',
                phone: '',
                role: 'Chuyên gia chăm sóc',
                shift: '8h-12h',
                degree: 'Chứng chỉ Chuyên môn PetCare Quốc tế'
            };
            this.adminStaffModalOpen = true;
        },
        openEditStaffModal(staff) {
            if (!staff && this.staffList && this.staffList.length > 0) staff = this.staffList[0];
            if (!staff) return;
            this.isEditingStaff = true;
            this.staffForm = {
                staffId: staff.staffId,
                name: staff.name,
                phone: staff.phone,
                role: staff.role,
                shift: staff.shift,
                degree: staff.degree || ''
            };
            this.adminStaffModalOpen = true;
        },
        submitStaffForm() {
            if (!this.staffForm.name) return;
            if (this.isEditingStaff) {
                const s = this.staffList.find(st => st.staffId === this.staffForm.staffId);
                if (s) {
                    s.name = this.staffForm.name;
                    s.phone = this.staffForm.phone;
                    s.role = this.staffForm.role;
                    s.shift = this.staffForm.shift;
                    s.degree = this.staffForm.degree;
                    this.showToast('✅ Đã cập nhật thông tin nhân sự ' + s.name + ' thành công!');
                }
            } else {
                const newStaff = {
                    id: this.staffForm.staffId,
                    staffId: this.staffForm.staffId,
                    name: this.staffForm.name,
                    phone: this.staffForm.phone,
                    role: this.staffForm.role,
                    shift: this.staffForm.shift,
                    degree: this.staffForm.degree,
                    weeklySchedule: ['T2', 'T3', 'T4', 'T5', 'T6'],
                    schedule: { T2: true, T3: true, T4: true, T5: true, T6: true, T7: false, CN: false },
                    avatar: 'https://images.unsplash.com/photo-1534528741775-53994a69daeb?w=150',
                    bio: 'Chuyên viên chăm sóc thú cưng tận tâm và giàu kinh nghiệm.'
                };
                this.staffList.push(newStaff);
                this.showToast('✅ Đã thêm nhân sự ' + newStaff.name + ' vào hệ thống!');
            }
            this.adminStaffModalOpen = false;
        },
        deleteStaffPrompt() {
            if (!this.staffList || this.staffList.length === 0) return;
            const staff = this.staffList[this.staffList.length - 1];
            if (confirm('Bạn có chắc chắn muốn xóa nhân sự "' + staff.name + '" (' + staff.staffId + ') khỏi danh sách?')) {
                this.staffList.pop();
                this.showToast('🗑️ Đã xóa nhân sự ' + staff.name + ' thành công!');
            }
        },

        scrollToUrgentTasks() {
            const el = document.getElementById('urgent-tasks-section');
            if (el) el.scrollIntoView({ behavior: 'smooth' });
        },

        // ===================================================================
        // MODULE ĐỘC LẬP hrAgent: { ... }
        // Dán nguyên khối vào bên trong superPetCareApp() ở file part5_js.py
        // ===================================================================
        hrAgent: {
          // 1. Navigation & UI State
          activeTab: 'recruitment',
          toasts: [],
          liveClockTime: '',
          liveClockDate: '',

          // 2. Gemini Brain & Dynamic Model Scanner State (Để trống apiKey khi đẩy GitHub)
          apiKey: '',
          showApiKey: false,
          isScanningModels: false,
          selectedModel: 'gemini-3.5-flash-lite',
          availableModels: [
            { id: 'gemini-3.5-flash-lite', label: 'gemini-3.5-flash-lite (Khuyên dùng)' },
            { id: 'gemini-3.5-flash', label: 'gemini-3.5-flash' },
            { id: 'gemini-3.1-flash', label: 'gemini-3.1-flash' },
            { id: 'gemini-3.1-pro', label: 'gemini-3.1-pro' },
            { id: 'gemini-2.5-pro', label: 'gemini-2.5-pro' }
          ],

          // 3. Function 1: Agent 1 (Ms. Rosy HR Admin)
          rosyInput: '',
          isRosyTyping: false,
          rosyMessages: [
            {
              role: 'assistant',
              time: 'Hôm nay',
              text: 'Xin chào! Tôi là Ms. Rosy - Trợ lý Trưởng phòng Hành chính Nhân sự của PetCare360 (88 Nguyễn Thị Minh Khai, Q.1).\\nTôi có thể hỗ trợ bạn:\\n1. Tính chi phí tuyển dụng (Phổ thông 2-5tr, Senior 5-7tr, Mid-Manager 20-30tr, Top-Manager 3-6 tháng lương) tách bạch với quỹ lương vận hành (bình quân 7.000.000đ/người/tháng).\\n2. Tư vấn nhân sự cho Spa, Grooming, Pet Hotel 40 phòng & PetShip.\\n3. Cùng Ms. Lucy họp đánh giá và chấm điểm CV ứng viên.'
            }
          ],

          // 4. Function 2: Agent 2 (Ms. Lucy CV Scanner)
          cvFileName: 'CV_TranThiMyDuyen_Groomer.pdf (Mẫu sẵn)',
          isParsingCv: false,
          isAnalyzingCv: false,
          showRawCv: false,
          cvRawText:
            'HỌ VÀ TÊN: Trần Thị Mỹ Duyên | Năm sinh: 1998 | SĐT: 0908.458.789 | Địa chỉ: Phường Đa Kao, Quận 1, TP.HCM (cách 88 Nguyễn Thị Minh Khai 1.2km).\\n' +
            'VỊ TRÍ ỨNG TUYỂN: Senior Groomer (Spa & Cắt tỉa tạo kiểu).\\n' +
            'HỌC VẤN: Tốt nghiệp Cao đẳng Kinh tế Đối ngoại; Chứng chỉ Grooming Level B tại Học viện Pet Art.\\n' +
            'KINH NGHIỆM: 4 năm liên tục (2022 - 2026) làm Senior Groomer tại Happy Pet Spa Q.3. Gắn bó ổn định, tìm kiếm công việc thu nhập chính lâu dài và cơ hội nâng cao tay nghề.\\n' +
            'KỸ NĂNG: Thành thạo tắm sấy Spa, cắt tỉa tạo kiểu Poodle/Corgi/Phốc sóc, kiên nhẫn trấn an thú cưng nhát nước, tư vấn bán chéo gói dưỡng lông.',
          cvStructured: {
            info: '- Họ tên: Trần Thị Mỹ Duyên (1998)\\n- SĐT: 0908.458.789 | Quận 1 (cách cơ sở 1.2km)\\n- Vị trí: Senior Groomer',
            education: '- Cao đẳng Kinh tế Đối ngoại\\n- Chứng chỉ Grooming Level B (Học viện Pet Art)',
            experience: '- 4 năm liên tục (2022-2026) làm Senior Groomer tại Happy Pet Spa Q.3. Gắn bó ổn định, tìm kiếm thu nhập chính & thăng tiến nghề nghiệp.',
            skills: '- Cắt tỉa tạo kiểu Poodle/Corgi, tắm sấy chuẩn Spa\\n- Kiên nhẫn trấn an thú cưng nhát nước, tư vấn bán chéo tốt'
          },

          // 5. Phòng họp AI Agents (Giới hạn tối đa 5 lượt)
          meetingMaxTurns: 5,
          meetingCurrentTurn: 0,
          isMeetingRunning: false,
          meetingTurns: [],
          meetingFinalSummary: null,

          // 6. Modal Xếp lịch phỏng vấn
          showInterviewModal: false,
          interviewForm: {
            candidateName: 'Trần Thị Mỹ Duyên',
            position: 'Senior Groomer',
            datetime: '',
            departmentLead: 'Anh Nguyễn Hoàng Nam (Trưởng nhóm Grooming)',
            messagePreview: ''
          },

          // 7. Function 3: 8 Nhân sự mẫu PetCare360 (Quỹ lương cơ bản = 56tr/tháng = 672tr/năm)
          recruitmentReserveBudget: 25000000,
          employees: [
            {
              id: 1,
              name: 'Trần Minh Quân',
              avatar: 'MQ',
              role: 'CEO kiêm Quản lý Vận hành',
              baseSalary: 12000000,
              workDays: 26,
              standardDays: 26,
              checkedInToday: true,
              shifts: ['Sáng', 'Chiều'],
              days: ['T2', 'T3', 'T4', 'T5', 'T6', 'T7'],
              kpiGroup: 'service',
              kpiCsat: 4.9,
              kpiCompletedTasks: 120,
              kpiOrders: 0,
              kpiCrossSellMillion: 0,
              kpiScore: 98
            },
            {
              id: 2,
              name: 'Lê Ngọc Ánh',
              avatar: 'NA',
              role: 'Marketing & CSKH',
              baseSalary: 7000000,
              workDays: 25,
              standardDays: 26,
              checkedInToday: true,
              shifts: ['Sáng', 'Chiều'],
              days: ['T2', 'T3', 'T4', 'T5', 'T6', 'T7'],
              kpiGroup: 'sales',
              kpiOrders: 145,
              kpiCrossSellMillion: 18.5,
              kpiCsat: 4.8,
              kpiCompletedTasks: 0,
              kpiScore: 95
            },
            {
              id: 3,
              name: 'Nguyễn Hoàng Nam',
              avatar: 'HN',
              role: 'Trưởng nhóm Grooming & Spa',
              baseSalary: 8000000,
              workDays: 26,
              standardDays: 26,
              checkedInToday: true,
              shifts: ['Sáng', 'Chiều'],
              days: ['T2', 'T3', 'T4', 'T6', 'T7', 'CN'],
              kpiGroup: 'service',
              kpiCsat: 4.9,
              kpiCompletedTasks: 110,
              kpiOrders: 0,
              kpiCrossSellMillion: 0,
              kpiScore: 96
            },
            {
              id: 4,
              name: 'Phạm Thảo Vy',
              avatar: 'TV',
              role: 'Chuyên viên Grooming & Spa',
              baseSalary: 6500000,
              workDays: 24,
              standardDays: 26,
              checkedInToday: true,
              shifts: ['Chiều', 'Tối'],
              days: ['T3', 'T4', 'T5', 'T6', 'T7', 'CN'],
              kpiGroup: 'service',
              kpiCsat: 4.7,
              kpiCompletedTasks: 95,
              kpiOrders: 0,
              kpiCrossSellMillion: 0,
              kpiScore: 92
            },
            {
              id: 5,
              name: 'Đặng Quốc Bảo',
              avatar: 'QB',
              role: 'Chăm sóc Pet Hotel (40 phòng)',
              baseSalary: 6000000,
              workDays: 25,
              standardDays: 26,
              checkedInToday: true,
              shifts: ['Sáng', 'Chiều'],
              days: ['T2', 'T3', 'T4', 'T5', 'T7', 'CN'],
              kpiGroup: 'service',
              kpiCsat: 4.8,
              kpiCompletedTasks: 140,
              kpiOrders: 0,
              kpiCrossSellMillion: 0,
              kpiScore: 94
            },
            {
              id: 6,
              name: 'Võ Thị Thu Hà',
              avatar: 'TH',
              role: 'Chăm sóc Pet Hotel & Spa',
              baseSalary: 6000000,
              workDays: 24,
              standardDays: 26,
              checkedInToday: false,
              shifts: ['Chiều', 'Tối'],
              days: ['T2', 'T4', 'T5', 'T6', 'T7', 'CN'],
              kpiGroup: 'service',
              kpiCsat: 4.6,
              kpiCompletedTasks: 128,
              kpiOrders: 0,
              kpiCrossSellMillion: 0,
              kpiScore: 90
            },
            {
              id: 7,
              name: 'Bùi Thanh Tùng',
              avatar: 'TT',
              role: 'Bán hàng, Kho & Kế toán',
              baseSalary: 7000000,
              workDays: 26,
              standardDays: 26,
              checkedInToday: false,
              shifts: ['Sáng', 'Chiều'],
              days: ['T2', 'T3', 'T4', 'T5', 'T6', 'T7'],
              kpiGroup: 'sales',
              kpiOrders: 160,
              kpiCrossSellMillion: 22.0,
              kpiCsat: 4.7,
              kpiCompletedTasks: 0,
              kpiScore: 93
            },
            {
              id: 8,
              name: 'Huỳnh Minh Khôi',
              avatar: 'MK',
              role: 'Tài xế PetShip (Bán thời gian)',
              baseSalary: 3500000,
              workDays: 18,
              standardDays: 20,
              checkedInToday: false,
              shifts: ['Sáng', 'Tối'],
              days: ['T3', 'T5', 'T6', 'T7', 'CN'],
              kpiGroup: 'sales',
              kpiOrders: 85,
              kpiCrossSellMillion: 4.5,
              kpiCsat: 4.8,
              kpiCompletedTasks: 0,
              kpiScore: 91
            }
          ],

          // 8. Function 4: Đào tạo On-Job (SOP) & Đào tạo Tập trung (3 yếu tố)
          activeSopModal: null,
          sopYoutubeInput: '',
          sopPlayerMode: 'canvas',
          sopIsPlaying: false,
          sopElapsedSeconds: 0,
          sopTotalDuration: 40,
          sopAnimFrameId: null,
          sopLastFrameTs: null,
          sopModules: [
            {
              id: 'sop-1',
              category: 'Spa & Grooming',
              duration: '25 phút',
              title: 'SOP 01: Quy trình Tắm sấy & Cắt tỉa 7 bước chuẩn Spa',
              summary: 'Kiểm tra da lông, vệ sinh tai/móng, tắm khử mùi 2 lần, sấy bông đúng nhiệt độ và cắt tỉa tạo kiểu an toàn.',
              videoTitle: 'Hướng dẫn tắm & cắt tỉa grooming chó mèo cơ bản',
              youtubeId: '',
              youtubeUrl: '',
              youtubeEmbedUrl: '',
              fallbackMp4Url: 'https://commondatastorage.googleapis.com/gtv-videos-bucket/sample/ForBiggerFun.mp4',
              completedCount: 7,
              steps: [
                'Tiếp nhận bé, kiểm tra tình trạng ve rận/viêm da và chụp ảnh trước dịch vụ.',
                'Chải gỡ rối lông trước khi làm ướt, cắt móng và vệ sinh tuyến hôi.',
                'Tắm lần 1 bằng sữa tắm làm sạch sâu, tắm lần 2 bằng sữa tắm dưỡng mượt.',
                'Sấy khô ở mức nhiệt 38-42°C, kết hợp chải tơi lông từ chân lên ngọn.',
                'Cắt tỉa tạo kiểu theo yêu cầu chủ nuôi và xịt dưỡng hoàn thiện.'
              ]
            },
            {
              id: 'sop-2',
              category: 'Pet Hotel 40 Phòng',
              duration: '30 phút',
              title: 'SOP 02: Vận hành & Chăm sóc lưu trú 40 phòng Pet Hotel',
              summary: 'Quy chuẩn khử khuẩn phòng riêng, theo dõi khẩu phần ăn uống, dắt dạo 2 lần/ngày và gửi video cập nhật cho chủ.',
              videoTitle: 'Quy trình vệ sinh & chăm sóc chuồng trại khách sạn thú cưng',
              youtubeId: '',
              youtubeUrl: '',
              youtubeEmbedUrl: '',
              fallbackMp4Url: 'https://commondatastorage.googleapis.com/gtv-videos-bucket/sample/ForBiggerBlazes.mp4',
              completedCount: 8,
              steps: [
                'Kiểm tra sổ tiêm phòng và tình trạng sức khỏe ngoại quan khi check-in phòng.',
                'Khử khuẩn toàn bộ khay ăn, đệm ngủ bằng dung dịch an toàn thú cưng mỗi sáng.',
                'Cho ăn đúng khung giờ và định lượng ghi trên bảng tên từng phòng.',
                'Quay clip 15 giây lúc bé ăn/chơi gửi qua Zalo cho khách hàng mỗi ngày.'
              ]
            },
            {
              id: 'sop-3',
              category: 'PetShip Vận Chuyển',
              duration: '15 phút',
              title: 'SOP 03: Giao nhận đưa đón thú cưng PetShip 3 bước',
              summary: 'Đảm bảo lồng vận chuyển khóa 2 chốt, điều hòa thoáng khí và xác nhận bàn giao tận tay chủ nuôi tại Quận 1 & lân cận.',
              videoTitle: 'Hướng dẫn đưa thú cưng vào lồng vận chuyển an toàn',
              youtubeId: '',
              youtubeUrl: '',
              youtubeEmbedUrl: '',
              fallbackMp4Url: 'https://commondatastorage.googleapis.com/gtv-videos-bucket/sample/ForBiggerEscapes.mp4',
              completedCount: 6,
              steps: [
                'Bước 1 (Đón bé): Kiểm tra lồng chuyên dụng, khóa 2 chốt an toàn và chụp ảnh xác nhận tại nhà khách.',
                'Bước 2 (Di chuyển): Giữ nhiệt độ xe ổn định, chạy êm, tuyệt đối không mở cửa lồng giữa đường.',
                'Bước 3 (Bàn giao): Giao bé trực tiếp cho lễ tân/chủ nuôi và ký xác nhận hoàn tất chuyến.'
              ]
            },
            {
              id: 'sop-4',
              category: 'An Toàn Lao Động',
              duration: '20 phút',
              title: 'SOP 04: Kỹ năng trấn an & Xử lý thú cưng nhát nước, hung dữ',
              summary: 'Nhận biết ngôn ngữ cơ thể stress của chó mèo, kỹ thuật giữ an toàn không gây hoảng loạn và phòng tránh cào cắn.',
              videoTitle: 'Kỹ năng trấn an tâm lý chó mèo sợ nước khi tắm sấy',
              youtubeId: '',
              youtubeUrl: '',
              youtubeEmbedUrl: '',
              fallbackMp4Url: 'https://commondatastorage.googleapis.com/gtv-videos-bucket/sample/ForBiggerJoy.mp4',
              completedCount: 8,
              steps: [
                'Quan sát dấu hiệu cảnh báo: cụp tai, gầm gừ nhẹ, liếm mép liên tục hoặc gồng cứng người.',
                'Cho bé làm quen mùi hương bàn tay 1-2 phút trước khi chạm vào vùng đầu/cổ.',
                'Sử dụng dây đai hỗ trợ hoặc rọ mõm mềm chuyên dụng khi cần thiết, luôn giữ giọng nói trầm ấm.'
              ]
            }
          ],
          trainingErrors: {
            time: false,
            location: false,
            topic: false
          },
          trainingForm: {
            cycle: 'Chu kỳ 1 tháng',
            time: '2026-12-20T09:00',
            location: 'Phòng họp Tầng 2 — 88 Nguyễn Thị Minh Khai, Q.1',
            topic: 'Nâng cao kỹ năng tư vấn bán chéo & Chuẩn hóa quy trình Pet Hotel 40 phòng'
          },
          trainingSessions: [
            {
              id: 1,
              cycle: 'Chu kỳ 1 tháng',
              timeFormatted: '09:00 - 20/12/2026',
              location: 'Phòng họp Tầng 2 — 88 Nguyễn Thị Minh Khai, Q.1',
              topic: 'Nâng cao kỹ năng tư vấn bán chéo & Chuẩn hóa quy trình Pet Hotel 40 phòng',
              announcementText:
                '[THÔNG BÁO ĐÀO TẠO TẬP TRUNG - PETCARE360]\\n' +
                '- Chu kỳ: Chu kỳ 1 tháng\\n' +
                '- Time (Thời gian): 09:00 - 20/12/2026\\n' +
                '- Location (Địa điểm): Phòng họp Tầng 2 — 88 Nguyễn Thị Minh Khai, Q.1\\n' +
                '- Topic (Chủ đề): Nâng cao kỹ năng tư vấn bán chéo & Chuẩn hóa quy trình Pet Hotel 40 phòng\\n' +
                'Đề nghị toàn thể 8 nhân sự có mặt đúng giờ!'
            }
          ],

          // 9. Function 5: Teambuilding & Động viên tinh thần
          isGeneratingTeambuilding: false,
          teambuildingSuggestions: [
            {
              title: 'PetCare360 Coffee & Boardgame Night (Tối thứ 6)',
              description: 'Tổ chức tiệc nhẹ pizza/trà sữa và chơi boardgame giải trí ngay tại sảnh sau 20h, kết hợp vinh danh "Gương mặt được thú cưng yêu thích nhất tháng".',
              budget: '1.800.000đ / 8 người'
            },
            {
              title: 'Workshop Làm Bánh Thưởng (Treats) Cho Thú Cưng & Tiệc BBQ',
              description: 'Cả team cùng tự tay làm bánh dinh dưỡng tặng các bé đang lưu trú tại Pet Hotel 40 phòng, sau đó liên hoan BBQ ấm cúng tại Quận 1.',
              budget: '3.200.000đ / 8 người'
            }
          ],
          teambuildingPlans: [
            {
              id: 101,
              date: '28/12/2026',
              title: 'Tiệc Tất Niên Nhỏ & Trao Thưởng CSAT Xuất Sắc Quý IV',
              description: 'Liên hoan ẩm thực Quận 1 và trao thưởng nóng cho nhân sự đạt điểm hài lòng khách hàng 4.9/5.0 sao.',
              budget: '4.000.000đ'
            }
          ],

          // 10. Function 6: Chấm công trực tuyến 1 chạm
          selectedAttendanceEmpId: 6,
          selectedAttendanceShift: 'Sáng (08:00)',
          attendanceDemoMode: 'realtime',
          attendanceLogs: [
            {
              id: 1001,
              empName: 'Trần Minh Quân',
              type: 'checkin',
              shift: 'Sáng (08:00)',
              timestamp: '07:52:14 - Hôm nay',
              status: 'Đúng giờ'
            },
            {
              id: 1002,
              empName: 'Lê Ngọc Ánh',
              type: 'checkin',
              shift: 'Sáng (08:00)',
              timestamp: '07:56:40 - Hôm nay',
              status: 'Đúng giờ'
            },
            {
              id: 1003,
              empName: 'Nguyễn Hoàng Nam',
              type: 'checkin',
              shift: 'Sáng (08:00)',
              timestamp: '07:58:05 - Hôm nay',
              status: 'Đúng giờ'
            },
            {
              id: 1004,
              empName: 'Phạm Thảo Vy',
              type: 'checkin',
              shift: 'Chiều (13:00)',
              timestamp: '12:55:19 - Hôm nay',
              status: 'Đúng giờ'
            },
            {
              id: 1005,
              empName: 'Đặng Quốc Bảo',
              type: 'checkin',
              shift: 'Sáng (08:00)',
              timestamp: '08:12:33 - Hôm nay',
              status: 'Đi trễ'
            }
          ],

          // =================================================================
          // COMPUTED GETTERS (ĐỒNG BỘ TỰ ĐỘNG GIỮA CÁC FUNCTION)
          // =================================================================
          get monthlyBaseSalary() {
            return this.employees.reduce((sum, emp) => sum + Number(emp.baseSalary || 0), 0);
          },
          get monthlyBaseSalaryMillion() {
            return Math.round(this.monthlyBaseSalary / 1000000);
          },
          get annualBaseSalaryMillion() {
            return Math.round((this.monthlyBaseSalary * 12) / 1000000);
          },
          get totalMonthlyBonus() {
            return this.employees.reduce((sum, emp) => sum + this.calculateEmpBonus(emp), 0);
          },
          get totalMonthlyPayroll() {
            return this.employees.reduce((sum, emp) => sum + this.calculateEmpTotalIncome(emp), 0);
          },
          get averageKpi() {
            if (!this.employees.length) return 0;
            const total = this.employees.reduce((sum, emp) => sum + Number(emp.kpiScore || 0), 0);
            return (total / this.employees.length).toFixed(1);
          },
          get todayCheckedInCount() {
            return this.employees.filter(e => e.checkedInToday).length;
          },
          get currentSopStepIndex() {
            const steps = this.activeSopModal?.steps || [];
            if (!steps.length) return 0;
            const stepDuration = this.sopTotalDuration / steps.length;
            const idx = Math.floor(this.sopElapsedSeconds / stepDuration);
            return Math.min(steps.length - 1, Math.max(0, idx));
          },

          // =================================================================
          // INITIALIZATION & LOCALSTORAGE PERSISTENCE
          // =================================================================
          init() {
            try {
              const savedKey = localStorage.getItem('petcare360_gemini_api_key');
              const savedModel = localStorage.getItem('petcare360_gemini_model');
              const savedModelsList = localStorage.getItem('petcare360_gemini_models_list');
              const savedEmployees = localStorage.getItem('petcare360_hr_employees');
              const savedLogs = localStorage.getItem('petcare360_hr_attendance_logs');

              const isBlockedModelId = (id) => {
                const lower = (id || '').toLowerCase();
                const blockedKeywords = [
                  'tts',
                  'audio',
                  'imagen',
                  'veo',
                  'embedding',
                  'aqa',
                  'gemini-1.5',
                  'gemini-2.0',
                  'gemini-2.5-flash'
                ];
                return blockedKeywords.some(kw => lower.includes(kw));
              };

              if (savedKey) this.apiKey = savedKey;
              if (savedModelsList) {
                const parsedList = JSON.parse(savedModelsList);
                if (Array.isArray(parsedList) && parsedList.length > 0) {
                  const cleanSavedList = parsedList.filter(m => !isBlockedModelId(m.id));
                  if (cleanSavedList.length > 0) {
                    this.availableModels = cleanSavedList;
                  }
                }
              }
              if (savedModel && !isBlockedModelId(savedModel)) {
                this.selectedModel = savedModel;
              } else {
                this.selectedModel = this.availableModels[0]?.id || 'gemini-3.5-flash-lite';
              }
              if (savedEmployees) {
                const parsedEmps = JSON.parse(savedEmployees);
                if (Array.isArray(parsedEmps) && parsedEmps.length === 8) {
                  this.employees = parsedEmps;
                }
              }
              if (savedLogs) {
                const parsedLogs = JSON.parse(savedLogs);
                if (Array.isArray(parsedLogs)) {
                  this.attendanceLogs = parsedLogs;
                }
              }
            } catch (e) {
              console.warn('Không thể đọc localStorage:', e);
            }

            // Đặt thời gian mặc định cho lịch phỏng vấn (ngày mai 10:00 sáng)
            const tomorrow = new Date(Date.now() + 86400000);
            tomorrow.setHours(10, 0, 0, 0);
            const tzOffset = tomorrow.getTimezoneOffset() * 60000;
            this.interviewForm.datetime = new Date(tomorrow - tzOffset).toISOString().slice(0, 16);
            this.updateInterviewTemplate();

            // Đồng hồ thời gian thực cho Function 6
            this.updateLiveClock();
            setInterval(() => this.updateLiveClock(), 1000);
          },

          updateLiveClock() {
            const now = new Date();
            this.liveClockTime = now.toLocaleTimeString('vi-VN', { hour: '2-digit', minute: '2-digit', second: '2-digit' });
            this.liveClockDate = now.toLocaleDateString('vi-VN', { weekday: 'long', day: '2-digit', month: '2-digit', year: 'numeric' });
          },

          saveApiConfig() {
            try {
              localStorage.setItem('petcare360_gemini_api_key', this.apiKey.trim());
              localStorage.setItem('petcare360_gemini_model', this.selectedModel);
              localStorage.setItem('petcare360_gemini_models_list', JSON.stringify(this.availableModels));
            } catch (e) {
              console.warn('Lỗi lưu cấu hình API:', e);
            }
          },

          saveHrState() {
            try {
              localStorage.setItem('petcare360_hr_employees', JSON.stringify(this.employees));
              localStorage.setItem('petcare360_hr_attendance_logs', JSON.stringify(this.attendanceLogs));
            } catch (e) {
              console.warn('Lỗi lưu dữ liệu HR:', e);
            }
          },

          showToast(title, message, type = 'success') {
            const id = Date.now() + Math.random();
            this.toasts.push({ id, title, message, type });
            setTimeout(() => {
              this.toasts = this.toasts.filter(t => t.id !== id);
            }, 4200);
          },

          copyText(text, successTitle = 'Đã sao chép!') {
            const textarea = document.createElement('textarea');
            textarea.value = text;
            textarea.style.position = 'fixed';
            textarea.style.opacity = '0';
            document.body.appendChild(textarea);
            textarea.select();
            try {
              document.execCommand('copy');
              this.showToast(successTitle, 'Nội dung đã sẵn sàng để dán vào Email hoặc Zalo.', 'success');
            } catch (err) {
              this.showToast('Không thể sao chép', 'Vui lòng bôi đen văn bản và nhấn Ctrl+C.', 'error');
            }
            document.body.removeChild(textarea);
          },

          formatCurrency(amount) {
            return new Intl.NumberFormat('vi-VN').format(Math.round(amount || 0)) + 'đ';
          },

          sanitizePlainText(text) {
            if (!text || typeof text !== 'string') return '';
            return text
              .replace(/\\$\\$/g, '')
              .replace(/\\$/g, '')
              .replace(/\\\\\\\\times/g, ' x ')
              .replace(/\\\\times/g, ' x ')
              .replace(/\\\\text\\{([^}]*)\\}/g, '$1')
              .replace(/\\*\\*/g, '')
              .replace(/^#{1,6}\\s*/gm, '')
              .replace(/[ \\t]{2,}/g, ' ')
              .trim();
          },

          // =================================================================
          // GEMINI API CONNECTOR & QUÉT MODEL TỰ ĐỘNG
          // =================================================================
          async scanAvailableModels() {
            const key = this.apiKey.trim();
            if (!key) {
              this.showToast('Thiếu API Key', 'Vui lòng nhập Google AI Studio API Key trước khi quét model.', 'warning');
              return;
            }

            this.isScanningModels = true;
            try {
              const url = `https://generativelanguage.googleapis.com/v1beta/models?key=${encodeURIComponent(key)}`;
              const res = await fetch(url);
              const data = await res.json();

              if (!res.ok) {
                throw new Error(data.error?.message || `HTTP ${res.status}`);
              }

              const blockedKeywords = [
                'tts',
                'audio',
                'imagen',
                'veo',
                'embedding',
                'aqa',
                'gemini-1.5',
                'gemini-2.0',
                'gemini-2.5-flash'
              ];

              const filtered = (data.models || [])
                .filter(m => {
                  const supportsGen =
                    Array.isArray(m.supportedGenerationMethods) &&
                    m.supportedGenerationMethods.includes('generateContent');
                  if (!supportsGen) return false;

                  const idLower = m.name.replace(/^models\\//, '').toLowerCase();
                  const isBlocked = blockedKeywords.some(kw => idLower.includes(kw));
                  if (isBlocked) return false;

                  return (
                    idLower.includes('gemini-3.5') ||
                    idLower.includes('gemini-3.1') ||
                    idLower.includes('gemini-3') ||
                    idLower.includes('gemini-2.5-pro')
                  );
                })
                .map(m => {
                  const id = m.name.replace(/^models\\//, '');
                  return {
                    id,
                    label: `${id}${m.displayName ? ' (' + m.displayName + ')' : ''}`
                  };
                });

              if (filtered.length === 0) {
                throw new Error('Không tìm thấy model dòng mới hỗ trợ văn bản (3.5 / 3.1 / 2.5-pro) phù hợp.');
              }

              const priorityOrder = [
                'gemini-3.5-flash-lite',
                'gemini-3.5-flash',
                'gemini-3.1-flash',
                'gemini-3.1-pro',
                'gemini-2.5-pro'
              ];

              filtered.sort((a, b) => {
                const idxA = priorityOrder.findIndex(p => a.id.toLowerCase().includes(p));
                const idxB = priorityOrder.findIndex(p => b.id.toLowerCase().includes(p));
                const rankA = idxA === -1 ? 99 : idxA;
                const rankB = idxB === -1 ? 99 : idxB;
                return rankA - rankB;
              });

              this.availableModels = filtered;
              const preferred =
                filtered.find(m => m.id.toLowerCase().includes('gemini-3.5-flash-lite')) ||
                filtered.find(m => m.id.toLowerCase().includes('gemini-3.5-flash')) ||
                filtered.find(m => m.id.toLowerCase().includes('gemini-3.1-flash')) ||
                filtered.find(m => m.id.toLowerCase().includes('gemini-3.1-pro')) ||
                filtered.find(m => m.id.toLowerCase().includes('gemini-2.5-pro')) ||
                filtered[0];
              this.selectedModel = preferred.id;
              this.saveApiConfig();

              this.showToast(
                'Quét Model thành công!',
                `Đã lọc ${filtered.length} model văn bản chuẩn. Tự động chọn: ${this.selectedModel}`,
                'success'
              );
            } catch (err) {
              this.showToast('Lỗi quét Model Gemini', err.message, 'error');
            } finally {
              this.isScanningModels = false;
            }
          },

          async callGeminiGenerate({ systemPrompt, userPrompt, jsonSchema = null }) {
            const key = this.apiKey.trim();
            if (!key) return null; // Trả về null để kích hoạt Demo Mode thông minh

            const modelName = this.selectedModel || 'gemini-3.5-flash-lite';
            const endpoint = `https://generativelanguage.googleapis.com/v1beta/models/${encodeURIComponent(modelName)}:generateContent?key=${encodeURIComponent(key)}`;

            const payload = {
              systemInstruction: {
                parts: [{ text: systemPrompt }]
              },
              contents: [
                {
                  role: 'user',
                  parts: [{ text: userPrompt }]
                }
              ],
              generationConfig: {
                temperature: 0.45
              }
            };

            if (jsonSchema) {
              payload.generationConfig.responseMimeType = 'application/json';
              payload.generationConfig.responseSchema = jsonSchema;
            }

            const response = await fetch(endpoint, {
              method: 'POST',
              headers: { 'Content-Type': 'application/json' },
              body: JSON.stringify(payload)
            });

            const data = await response.json();
            if (!response.ok) {
              throw new Error(data.error?.message || `Lỗi Gemini API (${response.status})`);
            }

            const text = data.candidates?.[0]?.content?.parts?.[0]?.text || '';
            return text;
          },

          getPetCareSystemContext() {
            return `Bạn đang làm việc cho hệ thống Quản trị Nhân sự của PetCare360 Admin.

QUY TẮC ĐỊNH DẠNG VĂN BẢN BẮT BUỘC (TUYỆT ĐỐI TUÂN THỦ):
1. Trả lời 100% bằng văn bản thuần (Plain Text) tiếng Việt CÓ DẤU ĐẦY ĐỦ, chuẩn chính tả (ví dụ: "Trần Thảo Tiên", "TRÚNG TUYỂN", "Cầu tiến và yêu nghề", "Trường học..."). Tuyệt đối KHÔNG viết tiếng Việt không dấu trong bất kỳ trường hợp nào, kể cả bên trong dữ liệu JSON. Trình bày rõ ràng bằng dấu gạch đầu dòng (-) hoặc số thứ tự (1., 2.).
2. Tuyệt đối KHÔNG sử dụng ký tự Markdown (như **, ###) và KHÔNG sử dụng mã công thức LaTeX (như $, $$, \\\\times, \\\\text{...}).
3. Mọi phép nhân phải viết bằng chữ x bình thường (ví dụ: 7.000.000đ x 2 = 14.000.000đ).

THÔNG TIN DOANH NGHIỆP & SỐ LIỆU NHÂN SỰ CHUẨN CỦA PETCARE360:
- Địa điểm duy nhất: 88 Nguyễn Thị Minh Khai, Quận 1, TP.HCM.
- Dịch vụ kinh doanh: Chỉ có Spa, Grooming, Pet Hotel (quy mô 40 phòng) và PetShip (vận chuyển thú cưng). TUYỆT ĐỐI KHÔNG CÓ khám chữa bệnh / phòng khám thú y.
- Khi trả lời các câu hỏi về ngân sách/chi phí, BẮT BUỘC phân biệt rõ 2 khái niệm sau:
  1. Chi phí tuyển dụng (phí đăng tin tuyển mới 1 nhân sự trên TopCV, Vieclam24h...):
     - Lao động phổ thông (Chăm sóc Hotel, PetShip): 2 - 5 triệu/người.
     - Senior (Groomer lành nghề, CSKH, Kế toán): 5 - 7 triệu/người.
     - Mid-Manager: 20 - 30 triệu/người.
     - Top-Manager: 3 - 6 tháng lương trung bình.
  2. Chi phí lương vận hành tại PetCare360:
     - Lương cơ bản bình quân là 7.000.000đ/người/tháng.
     - Tổng quỹ lương cơ bản 8 nhân sự = 56.000.000đ/tháng = 672.000.000đ/năm (chưa bao gồm phụ cấp, bảo hiểm và thưởng KPI).
- Khung chấm điểm ứng viên ASK: Attitude (Thái độ - BẮT BUỘC 100% mới nhận, dưới 100% là loại), Skill (Kỹ năng - 50% đến 80%), Knowledge (Kiến thức - 50% đến 80%).
- Phân loại 4 nhóm động lực: Nhóm 1 (Thất nghiệp tạm thời -> CẢNH BÁO LOẠI), Nhóm 2 (Thu nhập chính -> ƯU TIÊN NHẬN), Nhóm 3 (Cầu tiến/yêu nghề -> ƯU TIÊN NHẬN), Nhóm 4 (Đi làm cho vui/ít cam kết -> CẢNH BÁO LOẠI).`;
          },

          // =================================================================
          // FUNCTION 1: AGENT 1 (MS. ROSY HR ADMIN CHAT)
          // =================================================================
          sendQuickRosyPrompt(promptText) {
            this.rosyInput = promptText;
            this.sendRosyChat();
          },

          resetRosyChat() {
            this.rosyMessages = [
              {
                role: 'assistant',
                time: 'Vừa xong',
                text: 'Hội thoại đã được làm mới. Ms. Rosy sẵn sàng tư vấn tuyển dụng, bóc tách chi phí tuyển dụng với quỹ lương vận hành hoặc rà soát nhân sự cho PetCare360!'
              }
            ];
          },

          async sendRosyChat() {
            const text = this.rosyInput.trim();
            if (!text || this.isRosyTyping) return;

            const timeNow = new Date().toLocaleTimeString('vi-VN', { hour: '2-digit', minute: '2-digit' });
            this.rosyMessages.push({ role: 'user', time: timeNow, text });
            this.rosyInput = '';
            this.isRosyTyping = true;
            this.scrollRosyToBottom();

            try {
              const systemPrompt = `${this.getPetCareSystemContext()}
Vai trò của bạn: Ms. Rosy - Trưởng phòng Hành chính Nhân sự (HR Admin) của PetCare360. Phong cách chuyên nghiệp, sắc sảo, thực tế, trả lời ngắn gọn, có số liệu cụ thể bằng Plain Text (chỉ dùng dấu - hoặc 1., 2., tuyệt đối không dùng **, ###, $, $$, \\\\times).`;

              const aiReply = await this.callGeminiGenerate({
                systemPrompt,
                userPrompt: text
              });

              let finalReply = aiReply;
              if (!finalReply) {
                const lower = text.toLowerCase();
                if (lower.includes('ngân sách') || lower.includes('chi phí') || lower.includes('lương') || lower.includes('groomer') || lower.includes('hotel')) {
                  finalReply =
                    'Báo cáo chi tiết ngân sách nhân sự tại PetCare360 (88 Nguyễn Thị Minh Khai, Q.1), tách bạch rõ 2 khoản:\\n\\n' +
                    '1. Chi phí tuyển dụng (phí đăng tin tuyển mới trên TopCV, Vieclam24h...):\\n' +
                    '- 2 Senior Groomer (khung 5 - 7tr/người): 6.000.000đ x 2 = 12.000.000đ.\\n' +
                    '- 1 Nhân viên chăm sóc Pet Hotel phổ thông (khung 2 - 5tr/người): 3.500.000đ x 1 = 3.500.000đ.\\n' +
                    '- Tổng chi phí tuyển dụng dự kiến: 15.500.000đ (Định mức khác: Mid-Manager 20 - 30tr/người; Top-Manager 3 - 6 tháng lương trung bình).\\n\\n' +
                    '2. Chi phí lương vận hành tại PetCare360:\\n' +
                    '- Lương cơ bản bình quân: 7.000.000đ/người/tháng.\\n' +
                    '- Quỹ lương cơ bản hiện tại (8 nhân sự): 7.000.000đ x 8 = 56.000.000đ/tháng (tương đương 672.000.000đ/năm, chưa bao gồm phụ cấp, bảo hiểm và thưởng KPI).';
                } else if (lower.includes('thú y') || lower.includes('bác sĩ')) {
                  finalReply =
                    'Lưu ý quan trọng về định hướng dịch vụ:\\n' +
                    '- PetCare360 tại 88 Nguyễn Thị Minh Khai, Q.1 CHỈ cung cấp dịch vụ Spa, Grooming, Pet Hotel (40 phòng) và PetShip.\\n' +
                    '- Chúng ta KHÔNG có phòng khám thú y hay điều trị bệnh, vì vậy KHÔNG tuyển bác sĩ thú y để tránh sai định hướng vận hành và đội quỹ lương.';
                } else {
                  finalReply =
                    'Quy chuẩn sàng lọc nhân sự tại PetCare360:\\n' +
                    '1. Mô hình ASK:\\n' +
                    '- Attitude (Thái độ): Bắt buộc đạt 100% mới tuyển.\\n' +
                    '- Skill (Kỹ năng) & Knowledge (Kiến thức): Đạt 50% - 80% là có thể đào tạo On-Job.\\n' +
                    '2. Phân loại 4 nhóm động lực:\\n' +
                    '- Cảnh báo loại: Nhóm 1 (thất nghiệp tạm thời) và Nhóm 4 (đi làm cho vui, ít cam kết).\\n' +
                    '- Ưu tiên nhận: Nhóm 2 (thu nhập chính) và Nhóm 3 (cầu tiến, yêu thú cưng).';
                }
              }

              finalReply = this.sanitizePlainText(finalReply);

              this.rosyMessages.push({
                role: 'assistant',
                time: new Date().toLocaleTimeString('vi-VN', { hour: '2-digit', minute: '2-digit' }),
                text: finalReply
              });
            } catch (err) {
              this.showToast('Lỗi Ms. Rosy', err.message, 'error');
            } finally {
              this.isRosyTyping = false;
              this.scrollRosyToBottom();
            }
          },

          scrollRosyToBottom() {
            setTimeout(() => {
              const box = document.getElementById('rosyChatBox');
              if (box) box.scrollTop = box.scrollHeight;
            }, 50);
          },

          // =================================================================
          // FUNCTION 2: AGENT 2 (MS. LUCY — PDF.JS & PHÂN TÍCH 4 TIÊU CHÍ CV)
          // =================================================================
          async handlePdfUpload(event) {
            const file = event.target.files?.[0];
            if (!file) return;

            if (file.type !== 'application/pdf' && !file.name.toLowerCase().endsWith('.pdf')) {
              this.showToast('Sai định dạng tệp', 'Vui lòng chỉ tải lên file CV định dạng .pdf', 'error');
              return;
            }

            this.isParsingCv = true;
            this.cvFileName = file.name;
            this.meetingTurns = [];
            this.meetingCurrentTurn = 0;
            this.meetingFinalSummary = null;

            // Xóa dữ liệu mẫu cũ ngay lập tức để hiển thị trạng thái đang phân tích CV mới
            this.cvStructured = {
              info: 'Đang đọc và phân tích thông tin cá nhân từ CV mới...',
              education: 'Đang đọc và phân tích học vấn từ CV mới...',
              experience: 'Đang đọc và phân tích kinh nghiệm làm việc từ CV mới...',
              skills: 'Đang đọc và phân tích kỹ năng từ CV mới...'
            };

            try {
              const arrayBuffer = await file.arrayBuffer();
              if (!window.pdfjsLib) {
                throw new Error('Thư viện PDF.js chưa sẵn sàng.');
              }

              const pdf = await window.pdfjsLib.getDocument({ data: arrayBuffer }).promise;
              let extractedText = '';

              for (let pageNum = 1; pageNum <= pdf.numPages; pageNum++) {
                const page = await pdf.getPage(pageNum);
                const textContent = await page.getTextContent();
                let lastY = null;
                let pageLines = '';

                for (const item of textContent.items) {
                  const currentY = item.transform ? item.transform[5] : null;
                  if (lastY !== null && currentY !== null && Math.abs(currentY - lastY) > 5) {
                    pageLines += '\\n';
                  } else if (pageLines.length > 0 && !pageLines.endsWith('\\n') && !pageLines.endsWith(' ')) {
                    pageLines += ' ';
                  }
                  pageLines += item.str;
                  if (currentY !== null) lastY = currentY;
                }
                extractedText += pageLines.trim() + '\\n\\n';
              }

              extractedText = extractedText.trim();
              if (!extractedText) {
                throw new Error('File PDF không có lớp văn bản (có thể là ảnh scan). Vui lòng thử file PDF xuất từ Word/Canva.');
              }

              this.cvRawText = extractedText;
              this.isParsingCv = false;
              this.showToast('PDF.js đã trích xuất xong!', `Đã đọc ${pdf.numPages} trang (${extractedText.length} ký tự). Ms. Lucy đang phân tích...`, 'success');

              // Tự động gửi văn bản thô vừa trích xuất cho Gemini API phân tích 4 tiêu chí
              await this.analyzeCvWithLucy(extractedText);
            } catch (err) {
              this.isParsingCv = false;
              this.cvStructured = {
                info: 'Không trích xuất được dữ liệu từ file PDF.',
                education: 'Vui lòng kiểm tra lại file PDF.',
                experience: 'Không có dữ liệu.',
                skills: 'Không có dữ liệu.'
              };
              this.showToast('Lỗi đọc file PDF', err.message, 'error');
            } finally {
              event.target.value = '';
            }
          },

          loadSampleCv(sampleKey) {
            this.meetingTurns = [];
            this.meetingCurrentTurn = 0;
            this.meetingFinalSummary = null;

            if (sampleKey === 'senior_groomer') {
              this.cvFileName = 'CV_TranThiMyDuyen_Groomer.pdf (Mẫu 1 - Đạt)';
              this.cvRawText =
                'HỌ VÀ TÊN: Trần Thị Mỹ Duyên | Năm sinh: 1998 | SĐT: 0908.458.789 | Địa chỉ: Phường Đa Kao, Quận 1, TP.HCM (cách 88 Nguyễn Thị Minh Khai 1.2km).\\n' +
                'VỊ TRÍ ỨNG TUYỂN: Senior Groomer (Spa & Cắt tỉa tạo kiểu).\\n' +
                'HỌC VẤN: Tốt nghiệp Cao đẳng Kinh tế Đối ngoại; Chứng chỉ Grooming Level B tại Học viện Pet Art.\\n' +
                'KINH NGHIỆM: 4 năm liên tục (2022 - 2026) làm Senior Groomer tại Happy Pet Spa Q.3. Gắn bó ổn định, tìm kiếm công việc thu nhập chính lâu dài và cơ hội nâng cao tay nghề.\\n' +
                'KỸ NĂNG: Thành thạo tắm sấy Spa, cắt tỉa tạo kiểu Poodle/Corgi/Phốc sóc, kiên nhẫn trấn an thú cưng nhát nước, tư vấn bán chéo gói dưỡng lông.';
              this.cvStructured = {
                info: '- Họ tên: Trần Thị Mỹ Duyên (1998)\\n- SĐT: 0908.458.789 | Quận 1 (cách cơ sở 1.2km)\\n- Vị trí: Senior Groomer',
                education: '- Cao đẳng Kinh tế Đối ngoại\\n- Chứng chỉ Grooming Level B (Học viện Pet Art)',
                experience: '- 4 năm liên tục (2022-2026) làm Senior Groomer tại Happy Pet Spa Q.3. Gắn bó ổn định, tìm kiếm thu nhập chính & thăng tiến nghề nghiệp.',
                skills: '- Cắt tỉa tạo kiểu Poodle/Corgi, tắm sấy chuẩn Spa\\n- Kiên nhẫn trấn an thú cưng nhát nước, tư vấn bán chéo tốt'
              };
              this.interviewForm.candidateName = 'Trần Thị Mỹ Duyên';
              this.interviewForm.position = 'Senior Groomer';
            } else {
              this.cvFileName = 'CV_NguyenVanHung_ThuY.pdf (Mẫu 2 - Cảnh báo)';
              this.cvRawText =
                'HỌ VÀ TÊN: Nguyễn Văn Hùng | Năm sinh: 2002 | SĐT: 0912.334.556 | Địa chỉ: Quận 12, TP.HCM (cách Q.1 khoảng 16km).\\n' +
                'VỊ TRÍ ỨNG TUYỂN: Nhân viên chăm sóc Pet Hotel / Trợ lý Bác sĩ Thú y khám chữa bệnh.\\n' +
                'HỌC VẤN: Trung cấp Chăn nuôi Thú y.\\n' +
                'KINH NGHIỆM: Đã làm qua 4 công việc khác nhau trong 1 năm (mỗi nơi 1-2 tháng). Hiện đang thất nghiệp tạm thời, muốn đi làm tạm cho vui trong lúc chờ xin vào bệnh viện thú y.\\n' +
                'KỸ NĂNG: Biết tiêm truyền cơ bản, chưa từng làm Spa hay Grooming.';
              this.cvStructured = {
                info: '- Họ tên: Nguyễn Văn Hùng (2002)\\n- SĐT: 0912.334.556 | Quận 12 (cách cơ sở 16km)\\n- Vị trí: Chăm sóc Hotel / Trợ lý Thú y',
                education: '- Trung cấp Chăn nuôi Thú y (Thiên về khám chữa bệnh)',
                experience: '- Nhảy việc 4 nơi trong 1 năm (mỗi nơi 1-2 tháng). Đang thất nghiệp tạm thời, làm tạm cho vui chờ bệnh viện thú y.',
                skills: '- Tiêm truyền thú y cơ bản (Không phù hợp PetCare360 vì cơ sở không khám thú y)\\n- Chưa có kỹ năng Spa/Grooming'
              };
              this.interviewForm.candidateName = 'Nguyễn Văn Hùng';
              this.interviewForm.position = 'Chăm sóc Pet Hotel';
            }

            this.updateInterviewTemplate();
            this.showToast('Đã nạp CV mẫu', `Ms. Lucy đã phân loại xong 4 tiêu chí cho ${this.interviewForm.candidateName}.`, 'success');
          },

          async analyzeCvWithLucy(rawText) {
            if (!rawText || !rawText.trim()) return;
            this.isAnalyzingCv = true;

            const schema = {
              type: 'OBJECT',
              properties: {
                candidateName: {
                  type: 'STRING',
                  description: 'Họ và tên đầy đủ của ứng viên bằng tiếng Việt có dấu chuẩn chính tả (ví dụ: Trần Thảo Tiên).'
                },
                targetPosition: {
                  type: 'STRING',
                  description: 'Vị trí ứng tuyển viết bằng tiếng Việt có dấu đầy đủ, chuẩn chính tả.'
                },
                info: {
                  type: 'STRING',
                  description: 'Thông tin cá nhân viết bằng tiếng Việt có dấu đầy đủ, chuẩn chính tả, dùng gạch đầu dòng (-).'
                },
                education: {
                  type: 'STRING',
                  description: 'Thông tin học vấn (Trường học, chuyên ngành, GPA, chứng chỉ...) viết bằng tiếng Việt có dấu đầy đủ, chuẩn chính tả.'
                },
                experience: {
                  type: 'STRING',
                  description: 'Kinh nghiệm làm việc và hoạt động ngoại khóa viết bằng tiếng Việt có dấu đầy đủ, chuẩn chính tả.'
                },
                skills: {
                  type: 'STRING',
                  description: 'Kỹ năng chuyên môn, kỹ năng mềm, ngoại ngữ viết bằng tiếng Việt có dấu đầy đủ, chuẩn chính tả.'
                }
              },
              required: ['candidateName', 'targetPosition', 'info', 'education', 'experience', 'skills']
            };

            const systemPrompt = `${this.getPetCareSystemContext()}
Bạn là Ms. Lucy - Chuyên viên Sàng lọc CV (CV Screener) của PetCare360.
Nhiệm vụ: Đọc kỹ đoạn văn bản thô trích xuất từ file CV.pdf của ứng viên và bóc tách CHÍNH XÁC thông tin thật có trong CV vào 4 tiêu chí.
Yêu cầu định dạng & chính tả (BẮT BUỘC):
- Toàn bộ nội dung trong JSON trả về (candidateName, targetPosition, info, education, experience, skills) BẮT BUỘC phải viết 100% bằng tiếng Việt CÓ DẤU ĐẦY ĐỦ, chuẩn chính tả (ví dụ: "Trần Thảo Tiên", "Trường học...", "Kinh nghiệm làm việc...", "Kỹ năng..."). Tuyệt đối KHÔNG viết tiếng Việt không dấu (nếu tên ứng viên trong văn bản thô bị mất dấu do định dạng file PDF thì hãy khôi phục dấu tiếng Việt chính xác).
- Trình bày bằng văn bản thuần (Plain Text), dùng dấu gạch đầu dòng (-) hoặc số thứ tự (1., 2.). Tuyệt đối KHÔNG dùng ký tự **, ###, $, $$, \\\\times. Nếu mục nào trong CV không đề cập thì ghi rõ "Chưa đề cập trong CV", tuyệt đối không tự bịa thông tin:
1. info: Họ tên đầy đủ, năm sinh/tuổi, số điện thoại, email, địa chỉ cư trú, vị trí ứng tuyển.
2. education: Trường học, chuyên ngành, GPA (nếu có), bằng cấp, chứng chỉ (ví dụ MOS, Aptis, ngoại ngữ, chứng chỉ nghề...).
3. experience: Kinh nghiệm làm việc, hoạt động ngoại khóa, câu lạc bộ, dự án đã tham gia và thời gian gắn bó.
4. skills: Toàn bộ kỹ năng chuyên môn, kỹ năng mềm, tin học, ngoại ngữ và sở thích (nếu có).`;

            try {
              const aiJson = await this.callGeminiGenerate({
                systemPrompt,
                userPrompt: `Hãy phân tích nội dung CV thật dưới đây và trích xuất vào 4 tiêu chí (info, education, experience, skills) bằng tiếng Việt có dấu đầy đủ, chuẩn chính tả:\\n\\n${rawText.slice(0, 8000)}`,
                jsonSchema: schema
              });

              if (aiJson) {
                const cleanedJson = aiJson.replace(/^```json\\s*/i, '').replace(/```\\s*$/i, '').trim();
                const parsed = JSON.parse(cleanedJson);

                this.cvStructured = {
                  info: this.sanitizePlainText(parsed.info) || 'Chưa trích xuất được thông tin cá nhân.',
                  education: this.sanitizePlainText(parsed.education) || 'Chưa đề cập học vấn trong CV.',
                  experience: this.sanitizePlainText(parsed.experience) || 'Chưa đề cập kinh nghiệm làm việc trong CV.',
                  skills: this.sanitizePlainText(parsed.skills) || 'Chưa đề cập kỹ năng trong CV.'
                };

                if (parsed.candidateName) {
                  this.interviewForm.candidateName = this.sanitizePlainText(parsed.candidateName);
                }
                if (parsed.targetPosition) {
                  this.interviewForm.position = this.sanitizePlainText(parsed.targetPosition);
                }
                this.updateInterviewTemplate();

                this.showToast(
                  'Ms. Lucy đã phân tích xong CV!',
                  `Đã cập nhật dữ liệu thật của "${this.interviewForm.candidateName}" vào 4 tiêu chí.`,
                  'success'
                );
              } else {
                this.fallbackExtractRealCvText(rawText);
                this.showToast(
                  'Đã trích xuất sơ bộ (Chế độ Demo)',
                  'Hãy nhập Google AI Studio API Key phía trên và bấm "Phân tích CV" để Ms. Lucy dùng Gemini AI bóc tách sâu hơn.',
                  'warning'
                );
              }
            } catch (err) {
              this.fallbackExtractRealCvText(rawText);
              this.showToast(
                'Lỗi gọi Gemini phân tích CV',
                `${err.message}. Hệ thống đã tạm trích xuất dữ liệu thô từ file PDF của bạn.`,
                'error'
              );
            } finally {
              this.isAnalyzingCv = false;
            }
          },

          fallbackExtractRealCvText(rawText) {
            const emailMatch = rawText.match(/[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\\.[a-zA-Z]{2,}/);
            const phoneMatch = rawText.match(/(\\+84|0)[0-9\\s.-]{8,13}/);
            const lines = rawText.split('\\n').map(l => l.trim()).filter(Boolean);

            const eduMatch = rawText.match(/(HỌC VẤN|EDUCATION)[\\s\\S]{0,280}/i);
            const expMatch = rawText.match(/(KINH NGHIỆM|HOẠT ĐỘNG NGOẠI KHÓA|EXPERIENCE)[\\s\\S]{0,320}/i);
            const skillMatch = rawText.match(/(KỸ NĂNG|SKILLS|CHỨNG CHỈ)[\\s\\S]{0,320}/i);

            this.cvStructured = {
              info: this.sanitizePlainText(
                `- Tệp CV: ${this.cvFileName}\\n` +
                `- Trích đoạn đầu: ${lines.slice(0, 2).join(' | ')}\\n` +
                (emailMatch ? `- Email: ${emailMatch[0]}\\n` : '') +
                (phoneMatch ? `- SĐT: ${phoneMatch[0].trim()}` : '')
              ),
              education: eduMatch ? this.sanitizePlainText(eduMatch[0]) : '- Xem chi tiết học vấn trong phần văn bản thô bên dưới.',
              experience: expMatch ? this.sanitizePlainText(expMatch[0]) : '- Chưa tách riêng mục kinh nghiệm (nhập API Key để Gemini AI phân tích chi tiết).',
              skills: skillMatch ? this.sanitizePlainText(skillMatch[0]) : '- Xem danh sách kỹ năng trong văn bản thô bên dưới.'
            };
            this.interviewForm.candidateName = this.cvFileName.replace(/\\.pdf$/i, '');
            this.updateInterviewTemplate();
          },

          // =================================================================
          // PHÒNG HỌP AI AGENTS (MS. LUCY × MS. ROSY - GIỚI HẠN TỐI ĐA 5 LƯỢT)
          // =================================================================
          async startAiMeetingRoom() {
            if (!this.cvRawText || this.isMeetingRunning) return;

            this.isMeetingRunning = true;
            this.meetingTurns = [];
            this.meetingCurrentTurn = 0;
            this.meetingFinalSummary = null;

            const isPositiveSample =
              this.cvRawText.includes('Trần Thị Mỹ Duyên') ||
              (!this.cvRawText.includes('thất nghiệp tạm thời') && !this.cvRawText.includes('cho vui'));

            try {
              if (this.apiKey.trim()) {
                const meetingSchema = {
                  type: 'OBJECT',
                  properties: {
                    turns: {
                      type: 'ARRAY',
                      items: {
                        type: 'OBJECT',
                        properties: {
                          turnNumber: { type: 'INTEGER' },
                          speaker: {
                            type: 'STRING',
                            description: 'Tên người phát biểu (Ms. Lucy hoặc Ms. Rosy).'
                          },
                          roleTitle: {
                            type: 'STRING',
                            description: 'Chức danh bằng tiếng Việt có dấu đầy đủ.'
                          },
                          content: {
                            type: 'STRING',
                            description: 'Nội dung phát biểu viết bằng tiếng Việt có dấu đầy đủ, chuẩn chính tả.'
                          }
                        },
                        required: ['turnNumber', 'speaker', 'roleTitle', 'content']
                      }
                    },
                    finalSummary: {
                      type: 'OBJECT',
                      properties: {
                        candidateName: {
                          type: 'STRING',
                          description: 'Họ và tên ứng viên bằng tiếng Việt có dấu đầy đủ, chuẩn chính tả (ví dụ: Trần Thảo Tiên).'
                        },
                        passed: { type: 'BOOLEAN' },
                        verdictBadge: {
                          type: 'STRING',
                          description: 'Nhãn kết luận bằng tiếng Việt có dấu đầy đủ, chữ in hoa (ví dụ: TRÚNG TUYỂN • MỜI PHỎNG VẤN hoặc CẢNH BÁO LOẠI • KHÔNG ĐẠT ASK).'
                        },
                        ask: {
                          type: 'OBJECT',
                          properties: {
                            attitude: { type: 'INTEGER' },
                            skill: { type: 'INTEGER' },
                            knowledge: { type: 'INTEGER' }
                          },
                          required: ['attitude', 'skill', 'knowledge']
                        },
                        motivationGroup: { type: 'INTEGER' },
                        motivationLabel: {
                          type: 'STRING',
                          description: 'Tên nhóm động lực bằng tiếng Việt có dấu đầy đủ, chuẩn chính tả (ví dụ: Nhóm 2 (Thu nhập chính) & Nhóm 3 (Cầu tiến và yêu nghề)).'
                        },
                        motivationNote: {
                          type: 'STRING',
                          description: 'Nhận xét chi tiết về động lực và mức độ phù hợp bằng tiếng Việt có dấu đầy đủ, chuẩn chính tả.'
                        }
                      },
                      required: ['candidateName', 'passed', 'verdictBadge', 'ask', 'motivationGroup', 'motivationLabel', 'motivationNote']
                    }
                  },
                  required: ['turns', 'finalSummary']
                };

                const systemPrompt = `${this.getPetCareSystemContext()}
Hãy mô phỏng cuộc họp hội đồng tuyển dụng giữa 2 AI Agent gồm ĐÚNG 5 LƯỢT (turnNumber từ 1 đến 5).
Yêu cầu định dạng & chính tả (BẮT BUỘC):
- Toàn bộ nội dung phát biểu (turns) và toàn bộ Biên bản chốt đánh giá (finalSummary: candidateName, verdictBadge, motivationLabel, motivationNote) BẮT BUỘC phải viết 100% bằng tiếng Việt CÓ DẤU ĐẦY ĐỦ, chuẩn chính tả (ví dụ: "Trần Thảo Tiên", "TRÚNG TUYỂN", "Cầu tiến và yêu nghề", "Trường học..."). Tuyệt đối KHÔNG viết tiếng Việt không dấu.
- Viết bằng văn bản thuần (Plain Text) tiếng Việt, trình bày bằng dấu gạch đầu dòng (-) hoặc số thứ tự (1., 2.). Tuyệt đối KHÔNG dùng **, ###, $, $$, \\\\times. Phép nhân viết bằng chữ x bình thường.
Nội dung từng lượt:
- Lượt 1: Ms. Lucy (CV Screener) trình bày tóm tắt 4 tiêu chí CV (Info, Education, Experience, Skills).
- Lượt 2: Ms. Rosy (HR Admin) đặt câu hỏi phản biện về Thái độ (Attitude 100%), khoảng cách tới 88 Nguyễn Thị Minh Khai Q.1 và kiểm tra ứng viên có nhầm PetCare360 là phòng khám thú y hay không.
- Lượt 3: Ms. Lucy (CV Screener) đối chiếu dữ liệu CV trả lời, đánh giá Skill (50-80%), Knowledge (50-80%) và phân tích dấu hiệu thuộc Nhóm động lực 1, 2, 3 hay 4.
- Lượt 4: Ms. Rosy (HR Admin) cân đối chi phí tuyển dụng (2-5tr phổ thông / 5-7tr Senior) với quỹ lương vận hành (bình quân 7.000.000đ/người/tháng) và rủi ro nghỉ việc.
- Lượt 5: Ms. Rosy (HR Admin) CHỐT KẾT QUẢ cuối cùng: Điểm ASK (Attitude bắt buộc 100% mới nhận, Skill 50-80%, Knowledge 50-80%) và phân loại 4 Nhóm động lực (cảnh báo loại Nhóm 1 & Nhóm 4; ưu tiên Nhóm 2 & Nhóm 3).`;

                const rawJson = await this.callGeminiGenerate({
                  systemPrompt,
                  userPrompt: `Hãy họp đánh giá CV sau đây trong đúng 5 lượt và xuất toàn bộ dữ liệu JSON bằng tiếng Việt có dấu đầy đủ, chuẩn chính tả:\\n\\n${this.cvRawText.slice(0, 5000)}`,
                  jsonSchema: meetingSchema
                });

                const cleanedJson = rawJson.replace(/^```json\\s*/i, '').replace(/```\\s*$/i, '').trim();
                const parsed = JSON.parse(cleanedJson);
                const turnsList = (parsed.turns || []).slice(0, 5).map(t => ({
                  ...t,
                  speaker: this.sanitizePlainText(t.speaker),
                  roleTitle: this.sanitizePlainText(t.roleTitle),
                  content: this.sanitizePlainText(t.content)
                }));

                for (let i = 0; i < turnsList.length; i++) {
                  this.meetingCurrentTurn = i + 1;
                  this.meetingTurns.push(turnsList[i]);
                  await new Promise(r => setTimeout(r, 450));
                }

                if (parsed.finalSummary) {
                  this.meetingFinalSummary = {
                    ...parsed.finalSummary,
                    candidateName: this.sanitizePlainText(parsed.finalSummary.candidateName),
                    verdictBadge: this.sanitizePlainText(parsed.finalSummary.verdictBadge),
                    motivationLabel: this.sanitizePlainText(parsed.finalSummary.motivationLabel),
                    motivationNote: this.sanitizePlainText(parsed.finalSummary.motivationNote)
                  };
                }
              } else {
                const demoScript = isPositiveSample
                  ? [
                      {
                        turnNumber: 1,
                        speaker: 'Ms. Lucy',
                        roleTitle: 'CV Screener',
                        content:
                          'Báo cáo Ms. Rosy, tôi vừa quét xong CV của ứng viên Trần Thị Mỹ Duyên ứng tuyển Senior Groomer:\\n' +
                          '- Info: Sinh năm 1998, ở Phường Đa Kao, Q.1 (chỉ cách cơ sở 88 Nguyễn Thị Minh Khai 1.2km).\\n' +
                          '- Education: Tốt nghiệp Cao đẳng & có Chứng chỉ Grooming Level B.\\n' +
                          '- Experience & Skills: 4 năm gắn bó liên tục tại 1 Spa thú cưng, thành thạo cắt tỉa Poodle/Corgi và tư vấn bán chéo.'
                      },
                      {
                        turnNumber: 2,
                        speaker: 'Ms. Rosy',
                        roleTitle: 'HR Admin',
                        content:
                          'Hồ sơ chuyên môn rất sáng và ở ngay Quận 1 là điểm cộng lớn. Tuy nhiên Ms. Lucy kiểm tra giúp tôi 2 điểm cốt lõi:\\n' +
                          '1. Thái độ (Attitude) khi xử lý thú cưng nhát nước/khó tính có đạt chuẩn 100% kiên nhẫn không?\\n' +
                          '2. Ứng viên có hiểu rõ PetCare360 chỉ làm Spa, Grooming, Pet Hotel 40 phòng & PetShip (không khám thú y) không?'
                      },
                      {
                        turnNumber: 3,
                        speaker: 'Ms. Lucy',
                        roleTitle: 'CV Screener',
                        content:
                          'Đối chiếu chi tiết trong CV: Ứng viên ghi rõ kinh nghiệm trấn an thú cưng nhát nước bằng sự kiên nhẫn, đúng định hướng Spa & Grooming của PetCare360.\\n' +
                          '- Về động lực làm việc: Ứng viên gắn bó 4 năm không nhảy việc, mục tiêu tìm nguồn thu nhập chính ổn định và phát triển tay nghề, thuộc Nhóm 2 (Thu nhập chính) kết hợp Nhóm 3 (Cầu tiến).'
                      },
                      {
                        turnNumber: 4,
                        speaker: 'Ms. Rosy',
                        roleTitle: 'HR Admin',
                        content:
                          'Rất tốt! Với vị trí Senior Groomer, chi phí đăng tin tuyển dụng là 5 - 7 triệu/người (tách biệt với mức lương cơ bản vận hành bình quân 7.000.000đ/tháng). Chi phí đào tạo On-Job rất thấp vì ứng viên đã có sẵn nền tảng vững và không có rủi ro nghỉ ngang như Nhóm 1 hay Nhóm 4.'
                      },
                      {
                        turnNumber: 5,
                        speaker: 'Ms. Rosy',
                        roleTitle: 'HR Admin - Chốt Hội đồng',
                        content:
                          'CHỐT KẾT QUẢ PHÒNG HỌP (LƯỢT 5/5):\\n' +
                          '1. Chấm điểm ASK: Attitude (Thái độ) = 100% (ĐẠT CHUẨN BẮT BUỘC) | Skill (Kỹ năng) = 78% (Đạt khung 50-80%) | Knowledge (Kiến thức) = 75% (Đạt khung 50-80%).\\n' +
                          '2. Phân loại động lực: Thuộc Nhóm 2 (Thu nhập chính) & Nhóm 3 (Cầu tiến) -> ƯU TIÊN TUYỂN DỤNG.\\n' +
                          '3. Quyết định: MỜI PHỎNG VẤN TRỰC TIẾP cùng Trưởng nhóm Grooming tại 88 Nguyễn Thị Minh Khai!'
                      }
                    ]
                  : [
                      {
                        turnNumber: 1,
                        speaker: 'Ms. Lucy',
                        roleTitle: 'CV Screener',
                        content:
                          'Báo cáo Ms. Rosy, tôi vừa phân tích CV của ứng viên Nguyễn Văn Hùng (2002, ở Quận 12) ứng tuyển vị trí Chăm sóc Pet Hotel / Trợ lý Bác sĩ Thú y:\\n' +
                          '- Học vấn: Trung cấp Chăn nuôi Thú y.\\n' +
                          '- Kinh nghiệm: Thay đổi 4 công việc trong 1 năm (mỗi nơi 1-2 tháng), hiện đang thất nghiệp tạm thời.'
                      },
                      {
                        turnNumber: 2,
                        speaker: 'Ms. Rosy',
                        roleTitle: 'HR Admin',
                        content:
                          'Khoan đã! Ứng viên đang nhầm lẫn nghiêm trọng: PetCare360 tại 88 Nguyễn Thị Minh Khai, Q.1 chỉ có Spa, Grooming, Pet Hotel 40 phòng & PetShip - hoàn toàn KHÔNG có khám chữa bệnh thú y!\\n' +
                          'Ngoài ra, lịch sử nhảy việc 4 nơi/năm cho thấy độ cam kết rất thấp.'
                      },
                      {
                        turnNumber: 3,
                        speaker: 'Ms. Lucy',
                        roleTitle: 'CV Screener',
                        content:
                          'Chính xác thưa Ms. Rosy. Trong CV ứng viên ghi rõ: "thất nghiệp tạm thời, muốn đi làm tạm 1-2 tháng cho vui trong lúc chờ xin vào bệnh viện thú y".\\n' +
                          '- Dấu hiệu này rơi thẳng vào Nhóm 1 (Thất nghiệp tạm thời) và Nhóm 4 (Đi làm vì vui/ít cam kết).'
                      },
                      {
                        turnNumber: 4,
                        speaker: 'Ms. Rosy',
                        roleTitle: 'HR Admin',
                        content:
                          'Nếu tuyển ứng viên này vào khu Pet Hotel 40 phòng, chúng ta sẽ tốn chi phí đăng tin tuyển dụng (2 - 5 triệu/người) và công sức đào tạo SOP nhưng ứng viên sẽ nghỉ ngang ngay khi bệnh viện thú y gọi. Hơn nữa Thái độ (Attitude) không đạt 100% cam kết.'
                      },
                      {
                        turnNumber: 5,
                        speaker: 'Ms. Rosy',
                        roleTitle: 'HR Admin - Chốt Hội đồng',
                        content:
                          'CHỐT KẾT QUẢ PHÒNG HỌP (LƯỢT 5/5):\\n' +
                          '1. Chấm điểm ASK: Attitude (Thái độ) = 60% (KHÔNG ĐẠT 100% - LOẠI THẲNG) | Skill = 45% | Knowledge = 55%.\\n' +
                          '2. Phân loại động lực: CẢNH BÁO ĐỎ - Thuộc Nhóm 1 (Thất nghiệp tạm thời) & Nhóm 4 (Đi làm cho vui).\\n' +
                          '3. Quyết định: LOẠI HỒ SƠ (Gửi thư cảm ơn tự động, không xếp lịch phỏng vấn).'
                      }
                    ];

                for (let i = 0; i < demoScript.length; i++) {
                  this.meetingCurrentTurn = i + 1;
                  this.meetingTurns.push({
                    ...demoScript[i],
                    content: this.sanitizePlainText(demoScript[i].content)
                  });
                  await new Promise(r => setTimeout(r, 550));
                }

                this.meetingFinalSummary = isPositiveSample
                  ? {
                      candidateName: 'Trần Thị Mỹ Duyên',
                      passed: true,
                      verdictBadge: 'ĐẠT CHUẨN • MỜI PHỎNG VẤN',
                      ask: { attitude: 100, skill: 78, knowledge: 75 },
                      motivationGroup: 2,
                      motivationLabel: 'Nhóm 2 (Thu nhập chính) & Nhóm 3 (Cầu tiến)',
                      motivationNote: 'Ưu tiên tuyển dụng: Gắn bó lâu dài, yêu nghề Spa/Grooming và ở ngay Quận 1.'
                    }
                  : {
                      candidateName: 'Nguyễn Văn Hùng',
                      passed: false,
                      verdictBadge: 'CẢNH BÁO LOẠI • KHÔNG ĐẠT ASK',
                      ask: { attitude: 60, skill: 45, knowledge: 55 },
                      motivationGroup: 1,
                      motivationLabel: 'Cảnh báo loại: Nhóm 1 (Thất nghiệp tạm thời) & Nhóm 4',
                      motivationNote: 'Rủi ro nghỉ ngang cao, nhầm lẫn PetCare360 là phòng khám thú y và Attitude dưới 100%.'
                    };
              }

              if (this.meetingFinalSummary?.candidateName) {
                this.interviewForm.candidateName = this.meetingFinalSummary.candidateName;
                this.updateInterviewTemplate();
              }

              this.showToast('Hoàn tất họp 5/5 lượt!', 'Ms. Rosy đã chốt bảng điểm ASK và phân loại 4 Nhóm động lực.', 'success');
            } catch (err) {
              this.showToast('Lỗi Phòng họp AI', err.message, 'error');
            } finally {
              this.isMeetingRunning = false;
            }
          },

          // =================================================================
          // XẾP LỊCH PHỎNG VẤN & GỬI THÔNG BÁO
          // =================================================================
          openInterviewModal() {
            this.updateInterviewTemplate();
            this.showInterviewModal = true;
          },

          updateInterviewTemplate() {
            const dt = this.interviewForm.datetime
              ? new Date(this.interviewForm.datetime).toLocaleString('vi-VN', {
                  hour: '2-digit',
                  minute: '2-digit',
                  day: '2-digit',
                  month: '2-digit',
                  year: 'numeric'
                })
              : '10:00 ngày mai';

            this.interviewForm.messagePreview =
              `Kính gửi bạn ${this.interviewForm.candidateName},\\n\\n` +
              `Phòng Hành chính Nhân sự PetCare360 trân trọng mời bạn tham dự buổi phỏng vấn trực tiếp cho vị trí ${this.interviewForm.position}.\\n\\n` +
              `- Thời gian: ${dt}\\n` +
              `- Địa điểm: PetCare360 — Số 88 Nguyễn Thị Minh Khai, Phường Đa Kao, Quận 1, TP.HCM\\n` +
              `- Hội đồng phỏng vấn: Ms. Rosy (HR Admin) & ${this.interviewForm.departmentLead}\\n\\n` +
              `Lưu ý: PetCare360 chuyên cung cấp dịch vụ Spa, Grooming, Pet Hotel 40 phòng & PetShip. Bạn vui lòng phản hồi xác nhận tham dự trước 17h00 hôm nay.\\n\\n` +
              `Trân trọng,\\nMs. Rosy — Phòng Nhân sự PetCare360.`;
          },

          confirmSendInterview() {
            this.showInterviewModal = false;
            this.showToast(
              'Đã xếp lịch & Gửi thư mời!',
              `Đã gửi thông báo phỏng vấn tới ${this.interviewForm.candidateName} cùng lịch nhắc cho ${this.interviewForm.departmentLead}.`,
              'success'
            );
          },

          // =================================================================
          // FUNCTION 3 & 5: TÍNH LƯƠNG, THƯỞNG KPI & BẬT/TẮT PHÂN CA
          // =================================================================
          recalculateEmpKpi(emp) {
            if (!emp) return;
            let rawScore = 0;

            if (emp.kpiGroup === 'sales') {
              const orderBaseline = emp.id === 8 ? 90 : 155;
              const crossSellBaseline = emp.id === 8 ? 5 : 20;
              const orderPoints = (Number(emp.kpiOrders || 0) / orderBaseline) * 50;
              const crossSellPoints = (Number(emp.kpiCrossSellMillion || 0) / crossSellBaseline) * 50;
              rawScore = orderPoints + crossSellPoints;
            } else {
              const csat = Number(emp.kpiCsat || 4.5);
              const csatPoints = ((csat - 3.5) / 1.5) * 50;
              const taskBaseline = (emp.id === 5 || emp.id === 6) ? 140 : (emp.id === 1 ? 122 : 98);
              const taskPoints = (Number(emp.kpiCompletedTasks || 0) / taskBaseline) * 50;
              rawScore = csatPoints + taskPoints;
            }

            // Cho phép điểm KPI vượt 100%, giới hạn tối đa 120%
            emp.kpiScore = Math.max(0, Math.min(120, Math.round(rawScore)));
            this.saveHrState();
          },

          onManualKpiInput(emp) {
            if (!emp) return;
            const val = Number(emp.kpiScore);
            if (Number.isNaN(val)) {
              emp.kpiScore = 0;
            } else if (val > 120) {
              emp.kpiScore = 120;
            } else if (val < 0) {
              emp.kpiScore = 0;
            }
            this.saveHrState();
          },

          calculateEmpBonus(emp) {
            let baseMetricBonus = 0;
            if (emp.kpiGroup === 'sales') {
              const orderBonus = Number(emp.kpiOrders || 0) * 5000;
              const crossSellBonus = Number(emp.kpiCrossSellMillion || 0) * 35000;
              baseMetricBonus = orderBonus + crossSellBonus;
            } else {
              const csat = Number(emp.kpiCsat || 4.5);
              const csatMultiplier = csat >= 4.9 ? 650000 : (csat >= 4.7 ? 450000 : 250000);
              const taskBonus = Number(emp.kpiCompletedTasks || 0) * 4000;
              baseMetricBonus = csatMultiplier + taskBonus;
            }

            // Hệ số thưởng theo % KPI (tối đa 120%, vượt 100% nhân thêm hệ số thưởng vượt chỉ tiêu 1.5x)
            const kpiPercent = Math.max(0, Math.min(120, Number(emp.kpiScore || 0)));
            const kpiMultiplier = kpiPercent <= 100
              ? (kpiPercent / 100)
              : (1 + ((kpiPercent - 100) * 1.5) / 100);

            return Math.round(baseMetricBonus * kpiMultiplier);
          },

          calculateEmpTotalIncome(emp) {
            const ratio = Math.min(1.15, Number(emp.workDays || 0) / Number(emp.standardDays || 26));
            const proratedBase = Math.round(Number(emp.baseSalary || 0) * ratio);
            return proratedBase + this.calculateEmpBonus(emp);
          },

          toggleEmployeeShift(empId, shiftName) {
            const emp = this.employees.find(e => e.id === empId);
            if (!emp) return;
            if (emp.shifts.includes(shiftName)) {
              emp.shifts = emp.shifts.filter(s => s !== shiftName);
            } else {
              emp.shifts.push(shiftName);
            }
            this.saveHrState();
          },

          toggleEmployeeDay(empId, day) {
            const emp = this.employees.find(e => e.id === empId);
            if (!emp) return;
            if (emp.days.includes(day)) {
              emp.days = emp.days.filter(d => d !== day);
            } else {
              emp.days.push(day);
            }
            this.saveHrState();
          },

          // =================================================================
          // FUNCTION 4: ĐÀO TẠO ON-JOB (SOP) & TẬP TRUNG (3 YẾU TỐ)
          // =================================================================
          extractYoutubeId(input) {
            if (!input || typeof input !== 'string') return '';
            const trimmed = input.trim();
            if (/^[a-zA-Z0-9_-]{11}$/.test(trimmed)) return trimmed;
            const patterns = [
              /(?:youtube\\.com\\/watch\\?v=|youtube\\.com\\/watch\\?.+&v=)([a-zA-Z0-9_-]{11})/,
              /youtu\\.be\\/([a-zA-Z0-9_-]{11})/,
              /youtube\\.com\\/embed\\/([a-zA-Z0-9_-]{11})/,
              /youtube\\.com\\/shorts\\/([a-zA-Z0-9_-]{11})/,
              /youtube\\.com\\/live\\/([a-zA-Z0-9_-]{11})/
            ];
            for (const regex of patterns) {
              const match = trimmed.match(regex);
              if (match && match[1]) return match[1];
            }
            return '';
          },

          normalizeYoutubeEmbedUrl(input) {
            const videoId = this.extractYoutubeId(input);
            if (!videoId) return '';
            return `https://www.youtube.com/embed/${videoId}`;
          },

          formatSopTime(seconds) {
            const total = Math.max(0, Math.floor(seconds || 0));
            const mins = String(Math.floor(total / 60)).padStart(2, '0');
            const secs = String(total % 60).padStart(2, '0');
            return `${mins}:${secs}`;
          },

          openSopViewer(sop) {
            this.stopSopCanvasPlayer();
            this.sopPlayerMode = 'canvas';
            const normalizedEmbed = this.normalizeYoutubeEmbedUrl(sop.youtubeUrl || sop.youtubeId);
            sop.youtubeEmbedUrl = normalizedEmbed || '';
            this.activeSopModal = sop;
            this.sopYoutubeInput = '';
            this.sopElapsedSeconds = 0;
            this.sopIsPlaying = true;
            this.sopLastFrameTs = null;
            setTimeout(() => this.startSopCanvasPlayer(), 40);
          },

          closeSopViewer() {
            this.stopSopCanvasPlayer();
            this.activeSopModal = null;
          },

          toggleSopPlayerMode() {
            if (this.sopPlayerMode === 'canvas') {
              if (!this.activeSopModal?.youtubeEmbedUrl) {
                if (this.sopYoutubeInput.trim()) {
                  this.updateSopYoutubeUrl();
                } else {
                  this.showToast(
                    'Chưa có link YouTube',
                    'Vui lòng dán link YouTube thật vào ô bên cạnh rồi bấm "Phát video".',
                    'warning'
                  );
                }
                return;
              }
              this.stopSopCanvasPlayer();
              this.sopPlayerMode = 'youtube';
              this.showToast(
                'Đã chuyển sang Trình phát YouTube',
                'Đang mở khung nhúng https://www.youtube.com/embed/ cho bản web thật.',
                'success'
              );
            } else {
              this.sopPlayerMode = 'canvas';
              this.sopIsPlaying = true;
              this.sopLastFrameTs = null;
              setTimeout(() => this.startSopCanvasPlayer(), 40);
              this.showToast(
                'Đã chuyển về Bài giảng Hoạt họa Nội bộ',
                'Trình phát HTML5 Canvas đang chạy mượt mà 100% nội bộ.',
                'success'
              );
            }
          },

          toggleSopCanvasPlay() {
            if (this.sopIsPlaying) {
              this.sopIsPlaying = false;
              this.renderSopCanvasFrame();
            } else {
              if (this.sopElapsedSeconds >= this.sopTotalDuration) {
                this.sopElapsedSeconds = 0;
              }
              this.sopIsPlaying = true;
              this.sopLastFrameTs = null;
              this.startSopCanvasPlayer();
            }
          },

          restartSopCanvas() {
            this.sopElapsedSeconds = 0;
            this.sopIsPlaying = true;
            this.sopLastFrameTs = null;
            this.startSopCanvasPlayer();
          },

          seekSopCanvas(event) {
            const bar = event.currentTarget;
            if (!bar) return;
            const rect = bar.getBoundingClientRect();
            const ratio = Math.max(0, Math.min(1, (event.clientX - rect.left) / rect.width));
            this.sopElapsedSeconds = ratio * this.sopTotalDuration;
            this.sopLastFrameTs = null;
            this.renderSopCanvasFrame();
          },

          startSopCanvasPlayer() {
            if (this.sopAnimFrameId) {
              cancelAnimationFrame(this.sopAnimFrameId);
              this.sopAnimFrameId = null;
            }
            const stepLoop = (timestamp) => {
              if (!this.activeSopModal || this.sopPlayerMode !== 'canvas') {
                this.sopAnimFrameId = null;
                return;
              }
              if (this.sopIsPlaying) {
                if (this.sopLastFrameTs !== null) {
                  const deltaSec = (timestamp - this.sopLastFrameTs) / 1000;
                  this.sopElapsedSeconds = Math.min(this.sopTotalDuration, this.sopElapsedSeconds + deltaSec);
                  if (this.sopElapsedSeconds >= this.sopTotalDuration) {
                    this.sopIsPlaying = false;
                  }
                }
                this.sopLastFrameTs = timestamp;
              } else {
                this.sopLastFrameTs = null;
              }

              this.renderSopCanvasFrame();
              if (this.sopIsPlaying) {
                this.sopAnimFrameId = requestAnimationFrame(stepLoop);
              } else {
                this.sopAnimFrameId = null;
              }
            };
            this.sopAnimFrameId = requestAnimationFrame(stepLoop);
          },

          stopSopCanvasPlayer() {
            this.sopIsPlaying = false;
            this.sopLastFrameTs = null;
            if (this.sopAnimFrameId) {
              cancelAnimationFrame(this.sopAnimFrameId);
              this.sopAnimFrameId = null;
            }
          },

          drawRoundedRect(ctx, x, y, w, h, r) {
            const radius = Math.min(r, w / 2, h / 2);
            ctx.beginPath();
            ctx.moveTo(x + radius, y);
            ctx.lineTo(x + w - radius, y);
            ctx.quadraticCurveTo(x + w, y, x + w, y + radius);
            ctx.lineTo(x + w, y + h - radius);
            ctx.quadraticCurveTo(x + w, y + h, x + w - radius, y + h);
            ctx.lineTo(x + radius, y + h);
            ctx.quadraticCurveTo(x, y + h, x, y + h - radius);
            ctx.lineTo(x, y + radius);
            ctx.quadraticCurveTo(x, y, x + radius, y);
            ctx.closePath();
          },

          wrapCanvasText(ctx, text, x, y, maxWidth, lineHeight, maxLines = 2) {
            const words = (text || '').split(' ');
            let line = '';
            let lineCount = 0;
            for (let n = 0; n < words.length; n++) {
              const testLine = line + words[n] + ' ';
              const metrics = ctx.measureText(testLine);
              if (metrics.width > maxWidth && n > 0) {
                ctx.fillText(line.trim(), x, y + lineCount * lineHeight);
                line = words[n] + ' ';
                lineCount++;
                if (lineCount >= maxLines) return;
              } else {
                line = testLine;
              }
            }
            if (lineCount < maxLines && line.trim()) {
              ctx.fillText(line.trim(), x, y + lineCount * lineHeight);
            }
          },

          renderSopCanvasFrame() {
            const canvas = document.getElementById('sopLectureCanvas');
            if (!canvas || !this.activeSopModal) return;
            const ctx = canvas.getContext('2d');
            if (!ctx) return;

            const W = canvas.width;
            const H = canvas.height;
            const t = this.sopElapsedSeconds;
            const sop = this.activeSopModal;
            const steps = sop.steps || [];
            const stepIdx = this.currentSopStepIndex;
            const currentStepText = steps[stepIdx] || sop.summary;

            // 1. Nền gradient hiện đại PetCare360 Academy
            const bgGrad = ctx.createLinearGradient(0, 0, W, H);
            bgGrad.addColorStop(0, '#0F172A');
            bgGrad.addColorStop(0.55, '#1E293B');
            bgGrad.addColorStop(1, '#0F172A');
            ctx.fillStyle = bgGrad;
            ctx.fillRect(0, 0, W, H);

            // Lưới trang trí nhẹ & hạt chuyển động nền
            ctx.strokeStyle = 'rgba(148, 163, 184, 0.06)';
            ctx.lineWidth = 1;
            for (let gx = 40; gx < W; gx += 48) {
              ctx.beginPath();
              ctx.moveTo(gx, 0);
              ctx.lineTo(gx, H);
              ctx.stroke();
            }
            for (let i = 0; i < 10; i++) {
              const px = ((i * 113 + t * 24) % (W - 80)) + 40;
              const py = 110 + Math.sin(t * 1.4 + i) * 140 + 140;
              ctx.fillStyle = i % 2 === 0 ? 'rgba(249, 115, 22, 0.14)' : 'rgba(56, 189, 248, 0.12)';
              ctx.beginPath();
              ctx.arc(px, py, 6 + (i % 4) * 3, 0, Math.PI * 2);
              ctx.fill();
            }

            // 2. Thanh tiêu đề trên cùng
            ctx.fillStyle = 'rgba(15, 23, 42, 0.85)';
            ctx.fillRect(0, 0, W, 64);
            ctx.strokeStyle = 'rgba(255, 255, 255, 0.08)';
            ctx.beginPath();
            ctx.moveTo(0, 64);
            ctx.lineTo(W, 64);
            ctx.stroke();

            // Badge thương hiệu
            this.drawRoundedRect(ctx, 28, 16, 178, 32, 10);
            ctx.fillStyle = '#F97316';
            ctx.fill();
            ctx.fillStyle = '#FFFFFF';
            ctx.font = 'bold 13px Inter, sans-serif';
            ctx.textAlign = 'left';
            ctx.fillText('PETCARE360 E-LEARNING', 40, 37);

            // Tên học phần SOP
            ctx.fillStyle = '#F8FAFC';
            ctx.font = 'bold 16px Inter, sans-serif';
            ctx.fillText(sop.title, 222, 37);

            // Badge tiến độ bước
            this.drawRoundedRect(ctx, W - 148, 16, 120, 32, 10);
            ctx.fillStyle = 'rgba(249, 115, 22, 0.18)';
            ctx.fill();
            ctx.strokeStyle = 'rgba(251, 146, 60, 0.5)';
            ctx.stroke();
            ctx.fillStyle = '#FDBA74';
            ctx.font = 'bold 13px Inter, sans-serif';
            ctx.textAlign = 'center';
            ctx.fillText(`BƯỚC ${stepIdx + 1} / ${steps.length}`, W - 88, 37);

            // 3. Khung sân khấu minh họa hoạt họa trung tâm
            const stageX = 44;
            const stageY = 86;
            const stageW = W - 88;
            const stageH = 310;
            this.drawRoundedRect(ctx, stageX, stageY, stageW, stageH, 22);
            ctx.fillStyle = 'rgba(30, 41, 59, 0.72)';
            ctx.fill();
            ctx.strokeStyle = 'rgba(255, 255, 255, 0.1)';
            ctx.lineWidth = 1.5;
            ctx.stroke();

            // Vẽ nhân vật & hoạt cảnh minh họa riêng cho từng SOP
            const cx = 270;
            const cy = 248 + Math.sin(t * 3.2) * 5;

            if (sop.id === 'sop-1') {
              // SOP 01: Spa & Grooming (Bàn spa, thú cưng, bong bóng xà phòng, luồng sấy / kéo tỉa)
              this.drawRoundedRect(ctx, 155, 315, 230, 18, 9);
              ctx.fillStyle = '#475569';
              ctx.fill();

              // Thân & đầu thú cưng đáng yêu
              ctx.fillStyle = '#FDE68A';
              ctx.beginPath();
              ctx.arc(cx, cy + 28, 44, 0, Math.PI * 2);
              ctx.fill();
              ctx.beginPath();
              ctx.arc(cx, cy - 24, 34, 0, Math.PI * 2);
              ctx.fill();
              // Tai cụp
              ctx.fillStyle = '#D97706';
              ctx.beginPath();
              ctx.ellipse(cx - 32, cy - 22, 11, 22, 0.25, 0, Math.PI * 2);
              ctx.ellipse(cx + 32, cy - 22, 11, 22, -0.25, 0, Math.PI * 2);
              ctx.fill();
              // Mắt & mũi
              ctx.fillStyle = '#0F172A';
              ctx.beginPath();
              ctx.arc(cx - 11, cy - 27, 4, 0, Math.PI * 2);
              ctx.arc(cx + 11, cy - 27, 4, 0, Math.PI * 2);
              ctx.arc(cx, cy - 17, 5, 0, Math.PI * 2);
              ctx.fill();

              // Hiệu ứng chuyển động theo bước
              for (let b = 0; b < 8; b++) {
                const bx = cx - 75 + b * 22 + Math.sin(t * 2 + b) * 8;
                const by = cy - 65 - ((t * 35 + b * 19) % 75);
                ctx.strokeStyle = stepIdx >= 3 ? '#FDBA74' : '#38BDF8';
                ctx.lineWidth = 2;
                ctx.beginPath();
                ctx.arc(bx, by, 7 + (b % 3) * 3, 0, Math.PI * 2);
                ctx.stroke();
              }
            } else if (sop.id === 'sop-2') {
              // SOP 02: Pet Hotel 40 Phòng (Lưới phòng VIP, khử khuẩn, bát ăn, sóng camera Zalo)
              for (let row = 0; row < 2; row++) {
                for (let col = 0; col < 4; col++) {
                  const rx = 135 + col * 68;
                  const ry = 148 + row * 72;
                  const isActiveRoom = (row * 4 + col) === (Math.floor(t * 2) % 8);
                  this.drawRoundedRect(ctx, rx, ry, 58, 58, 12);
                  ctx.fillStyle = isActiveRoom ? 'rgba(249, 115, 22, 0.35)' : 'rgba(15, 23, 42, 0.75)';
                  ctx.fill();
                  ctx.strokeStyle = isActiveRoom ? '#F97316' : 'rgba(148, 163, 184, 0.25)';
                  ctx.stroke();
                  ctx.fillStyle = isActiveRoom ? '#FFFFFF' : '#94A3B8';
                  ctx.font = 'bold 12px Inter, sans-serif';
                  ctx.textAlign = 'center';
                  ctx.fillText(`P.${(row * 4 + col + 1) * 5}`, rx + 29, ry + 34);
                }
              }
              // Nhãn tổng 40 phòng
              this.drawRoundedRect(ctx, 165, 305, 210, 32, 16);
              ctx.fillStyle = 'rgba(16, 185, 129, 0.2)';
              ctx.fill();
              ctx.fillStyle = '#34D399';
              ctx.font = 'bold 13px Inter, sans-serif';
              ctx.textAlign = 'center';
              ctx.fillText('40 PHÒNG KHỬ KHUẨN CHUẨN', 270, 326);
            } else if (sop.id === 'sop-3') {
              // SOP 03: Giao nhận PetShip 3 bước (Xe PetShip di chuyển mượt trên tuyến đường)
              ctx.strokeStyle = 'rgba(148, 163, 184, 0.35)';
              ctx.lineWidth = 4;
              ctx.beginPath();
              ctx.moveTo(115, 305);
              ctx.lineTo(425, 305);
              ctx.stroke();

              const progress = (t % 8) / 8;
              const vanX = 135 + progress * 210;
              this.drawRoundedRect(ctx, vanX, 232, 110, 56, 14);
              ctx.fillStyle = '#F97316';
              ctx.fill();
              this.drawRoundedRect(ctx, vanX + 74, 244, 28, 22, 6);
              ctx.fillStyle = '#BAE6FD';
              ctx.fill();
              ctx.fillStyle = '#FFFFFF';
              ctx.font = 'bold 12px Inter, sans-serif';
              ctx.textAlign = 'left';
              ctx.fillText('PetShip', vanX + 14, 266);

              // Bánh xe
              ctx.fillStyle = '#0F172A';
              ctx.beginPath();
              ctx.arc(vanX + 26, 292, 12, 0, Math.PI * 2);
              ctx.arc(vanX + 86, 292, 12, 0, Math.PI * 2);
              ctx.fill();

              // 3 mốc hành trình
              ['1. Đón bé', '2. Lồng 2 chốt', '3. Bàn giao'].forEach((label, idx) => {
                const mx = 135 + idx * 135;
                ctx.fillStyle = idx <= stepIdx ? '#34D399' : '#64748B';
                ctx.beginPath();
                ctx.arc(mx, 305, 7, 0, Math.PI * 2);
                ctx.fill();
                ctx.font = 'bold 11px Inter, sans-serif';
                ctx.textAlign = 'center';
                ctx.fillText(label, mx, 330);
              });
            } else {
              // SOP 04: Trấn an thú cưng nhát nước / hung dữ (Vòng sóng bình tĩnh & thanh giảm stress)
              for (let r = 1; r <= 3; r++) {
                const radius = 38 + r * 24 + Math.sin(t * 3 - r) * 6;
                ctx.strokeStyle = `rgba(52, 211, 153, ${0.42 - r * 0.1})`;
                ctx.lineWidth = 2.5;
                ctx.beginPath();
                ctx.arc(cx, cy - 8, radius, 0, Math.PI * 2);
                ctx.stroke();
              }
              ctx.fillStyle = '#10B981';
              ctx.beginPath();
              ctx.arc(cx, cy - 8, 36, 0, Math.PI * 2);
              ctx.fill();
              ctx.fillStyle = '#FFFFFF';
              ctx.font = 'bold 14px Inter, sans-serif';
              ctx.textAlign = 'center';
              ctx.fillText('AN TOÀN', cx, cy - 3);

              // Thanh đo độ bình tĩnh tăng dần
              this.drawRoundedRect(ctx, 155, 312, 230, 16, 8);
              ctx.fillStyle = '#0F172A';
              ctx.fill();
              const calmRatio = Math.min(1, 0.35 + (stepIdx + 1) * 0.22);
              this.drawRoundedRect(ctx, 155, 312, 230 * calmRatio, 16, 8);
              ctx.fillStyle = '#34D399';
              ctx.fill();
            }

            // 4. Khung nội dung thuyết minh bước SOP bên phải sân khấu
            const cardX = 485;
            const cardY = 115;
            const cardW = 395;
            const cardH = 250;
            this.drawRoundedRect(ctx, cardX, cardY, cardW, cardH, 18);
            ctx.fillStyle = 'rgba(15, 23, 42, 0.82)';
            ctx.fill();
            ctx.strokeStyle = 'rgba(249, 115, 22, 0.45)';
            ctx.lineWidth = 1.5;
            ctx.stroke();

            ctx.textAlign = 'left';
            ctx.fillStyle = '#FB923C';
            ctx.font = 'bold 13px Inter, sans-serif';
            ctx.fillText(`QUY TRÌNH THỰC HÀNH • BƯỚC ${stepIdx + 1}`, cardX + 24, cardY + 36);

            ctx.fillStyle = '#F8FAFC';
            ctx.font = 'bold 17px Inter, sans-serif';
            this.wrapCanvasText(ctx, currentStepText, cardX + 24, cardY + 72, cardW - 48, 26, 4);

            // Các chấm chỉ báo từng bước ở đáy thẻ
            steps.forEach((_, idx) => {
              const dotX = cardX + 24 + idx * 36;
              const dotY = cardY + cardH - 30;
              this.drawRoundedRect(ctx, dotX, dotY, idx === stepIdx ? 26 : 16, 7, 4);
              ctx.fillStyle = idx === stepIdx ? '#F97316' : (idx < stepIdx ? '#10B981' : '#334155');
              ctx.fill();
            });

            // 5. Thanh phụ đề chạy tự động phía dưới sân khấu
            this.drawRoundedRect(ctx, 44, 414, W - 88, 86, 16);
            ctx.fillStyle = 'rgba(15, 23, 42, 0.92)';
            ctx.fill();
            ctx.strokeStyle = 'rgba(255, 255, 255, 0.1)';
            ctx.stroke();

            ctx.fillStyle = '#FDBA74';
            ctx.font = 'bold 12px Inter, sans-serif';
            ctx.textAlign = 'left';
            ctx.fillText(`PHỤ ĐỀ HƯỚNG DẪN (${this.formatSopTime(t)} / ${this.formatSopTime(this.sopTotalDuration)}):`, 66, 440);

            ctx.fillStyle = '#FFFFFF';
            ctx.font = '500 15px Inter, sans-serif';
            this.wrapCanvasText(ctx, currentStepText, 66, 466, W - 132, 22, 2);

            // Overlay nút Play lớn nếu đang Tạm dừng
            if (!this.sopIsPlaying) {
              ctx.fillStyle = 'rgba(15, 23, 42, 0.45)';
              ctx.fillRect(0, 64, W, H - 64);
              ctx.fillStyle = '#F97316';
              ctx.beginPath();
              ctx.arc(W / 2, H / 2 + 12, 38, 0, Math.PI * 2);
              ctx.fill();
              ctx.fillStyle = '#FFFFFF';
              ctx.beginPath();
              ctx.moveTo(W / 2 - 10, H / 2 - 4);
              ctx.lineTo(W / 2 - 10, H / 2 + 28);
              ctx.lineTo(W / 2 + 18, H / 2 + 12);
              ctx.closePath();
              ctx.fill();
            }
          },

          updateSopYoutubeUrl() {
            if (!this.activeSopModal) return;
            const videoId = this.extractYoutubeId(this.sopYoutubeInput);
            const embedUrl = this.normalizeYoutubeEmbedUrl(this.sopYoutubeInput);
            if (!videoId || !embedUrl) {
              this.showToast(
                'Link YouTube không hợp lệ',
                'Vui lòng dán đúng định dạng link YouTube (watch?v=..., youtu.be/..., shorts/...).',
                'error'
              );
              return;
            }
            this.stopSopCanvasPlayer();
            this.sopPlayerMode = 'youtube';
            this.activeSopModal.youtubeId = videoId;
            this.activeSopModal.youtubeUrl = this.sopYoutubeInput.trim();
            this.activeSopModal.youtubeEmbedUrl = embedUrl;
            this.showToast('Đã chuyển sang Trình phát YouTube!', `Đang mở chuẩn nhúng: ${embedUrl}`, 'success');
          },

          completeSopModule(sopId) {
            const sop = this.sopModules.find(s => s.id === sopId);
            if (sop && sop.completedCount < 8) {
              sop.completedCount += 1;
            }
            this.activeSopModal = null;
            this.showToast('Hoàn thành học phần SOP', 'Tiến độ đào tạo On-Job đã được ghi nhận vào hồ sơ nhân sự.', 'success');
          },

          clearTrainingForm() {
            this.trainingForm.time = '';
            this.trainingForm.location = '';
            this.trainingForm.topic = '';
            this.trainingErrors = { time: false, location: false, topic: false };
            this.showToast(
              'Đã xóa trắng 3 ô để test!',
              'Hãy thử bấm "Xác thực 3 yếu tố & Gửi thông báo Training" để kiểm tra cơ chế chặn thiếu thông tin.',
              'warning'
            );
          },

          fillSampleTrainingForm() {
            this.trainingForm.time = '2026-12-20T09:00';
            this.trainingForm.location = 'Phòng họp Tầng 2 — 88 Nguyễn Thị Minh Khai, Q.1';
            this.trainingForm.topic = 'Nâng cao kỹ năng tư vấn bán chéo & Chuẩn hóa quy trình Pet Hotel 40 phòng';
            this.trainingErrors = { time: false, location: false, topic: false };
          },

          createTrainingSession() {
            const { cycle, time, location, topic } = this.trainingForm;
            const missingTime = !time || !time.trim();
            const missingLocation = !location || !location.trim();
            const missingTopic = !topic || !topic.trim();

            this.trainingErrors = {
              time: missingTime,
              location: missingLocation,
              topic: missingTopic
            };

            const missingList = [];
            if (missingTime) missingList.push('Time');
            if (missingLocation) missingList.push('Location');
            if (missingTopic) missingList.push('Topic');

            if (missingList.length > 0) {
              this.showToast(
                'Chặn gửi: Thiếu yếu tố bắt buộc!',
                `Vui lòng nhập đầy đủ: ${missingList.join(', ')} trước khi gửi thông báo!`,
                'error'
              );
              return;
            }

            const timeFormatted = new Date(time).toLocaleString('vi-VN', {
              hour: '2-digit',
              minute: '2-digit',
              day: '2-digit',
              month: '2-digit',
              year: 'numeric'
            });

            const announcementText =
              `[THÔNG BÁO ĐÀO TẠO TẬP TRUNG - PETCARE360]\\n` +
              `- Chu kỳ: ${cycle}\\n` +
              `- Time (Thời gian): ${timeFormatted}\\n` +
              `- Location (Địa điểm): ${location.trim()}\\n` +
              `- Topic (Chủ đề): ${topic.trim()}\\n` +
              `Đề nghị toàn thể 8 nhân sự PetCare360 sắp xếp ca và có mặt đầy đủ!`;

            this.trainingSessions.unshift({
              id: Date.now(),
              cycle,
              timeFormatted,
              location: location.trim(),
              topic: topic.trim(),
              announcementText
            });

            this.showToast(
              'Đã phát hành lịch Training!',
              'Đã kiểm tra đủ 3 yếu tố Time - Location - Topic và gửi thông báo tự động cho 8 nhân sự.',
              'success'
            );
          },

          // =================================================================
          // FUNCTION 5: MS. ROSY GỢI Ý TEAMBUILDING THỰC TẾ
          // =================================================================
          async askRosyForTeambuilding() {
            if (this.isGeneratingTeambuilding) return;
            this.isGeneratingTeambuilding = true;

            try {
              if (this.apiKey.trim()) {
                const schema = {
                  type: 'ARRAY',
                  items: {
                    type: 'OBJECT',
                    properties: {
                      title: {
                        type: 'STRING',
                        description: 'Tên hoạt động gắn kết viết 100% bằng tiếng Việt có dấu đầy đủ, chuẩn chính tả (ví dụ: Bữa Tối Gắn Kết & Chia Sẻ Kinh Nghiệm Chăm Sóc Thú Cưng).'
                      },
                      description: {
                        type: 'STRING',
                        description: 'Mô tả chi tiết hoạt động thực tế viết 100% bằng tiếng Việt có dấu đầy đủ, chuẩn chính tả, tuyệt đối không viết không dấu.'
                      },
                      budget: {
                        type: 'STRING',
                        description: 'Ngân sách dự kiến viết bằng tiếng Việt có dấu đầy đủ (ví dụ: 2.500.000đ / 8 người).'
                      }
                    },
                    required: ['title', 'description', 'budget']
                  }
                };

                const systemPrompt = `${this.getPetCareSystemContext()}
Hãy gợi ý 2 hoạt động teambuilding / gắn kết tinh thần thực tế, ấm cúng, chi phí tiết kiệm cho team 8 nhân sự làm dịch vụ thú cưng tại Quận 1 (tránh các trò chơi vận động ồn ào, nhàm chán, hình thức).
YÊU CẦU CHÍNH TẢ BẮT BUỘC: Toàn bộ dữ liệu JSON trả về (title, description, budget) BẮT BUỘC phải viết 100% bằng tiếng Việt CÓ DẤU ĐẦY ĐỦ, chuẩn chính tả (ví dụ: "Bữa Tối Gắn Kết Đội Ngũ PetCare360", "Ngân sách dự kiến: 2.500.000đ / 8 người"). Tuyệt đối KHÔNG viết tiếng Việt không dấu. Trình bày bằng Plain Text tiếng Việt, không dùng **, ###, $, $$, \\\\times.`;

                const rawJson = await this.callGeminiGenerate({
                  systemPrompt,
                  userPrompt: 'Gợi ý 2 hoạt động gắn kết thực tế cho 8 nhân sự PetCare360 bằng tiếng Việt có dấu đầy đủ, chuẩn chính tả 100%.',
                  jsonSchema: schema
                });

                const cleanedJson = rawJson.replace(/^```json\\s*/i, '').replace(/```\\s*$/i, '').trim();
                const parsed = JSON.parse(cleanedJson);
                if (Array.isArray(parsed) && parsed.length > 0) {
                  this.teambuildingSuggestions = parsed.map(item => ({
                    title: this.sanitizePlainText(item.title),
                    description: this.sanitizePlainText(item.description),
                    budget: this.sanitizePlainText(item.budget)
                  }));
                }
              } else {
                await new Promise(r => setTimeout(r, 600));
                this.teambuildingSuggestions = [
                  {
                    title: 'Bữa Tối Ẩm Thực Quận 1 & Chia Sẻ Câu Chuyện Khách Hàng Thú Vị',
                    description: 'Liên hoan lẩu/nướng ấm cúng gần 88 Nguyễn Thị Minh Khai, mỗi thành viên chia sẻ 1 kỷ niệm đáng nhớ khi chăm sóc các bé tại Spa/Hotel để nhận quà bốc thăm may mắn.',
                    budget: '2.400.000đ / 8 người'
                  },
                  {
                    title: 'Chuyến Đi Cà Phê Sân Vườn Thú Cưng Cuối Tuần (Theo Nhóm Ca)',
                    description: 'Chia 2 nhóm luân phiên buổi sáng cuối tuần trải nghiệm quán cà phê thú cưng nổi tiếng tại Sài Gòn để vừa thư giãn vừa học hỏi mô hình chăm sóc khách hàng.',
                    budget: '1.500.000đ / 8 người'
                  }
                ];
              }

              this.showToast('Ms. Rosy đã gợi ý xong!', 'Bạn có thể chọn ý tưởng phù hợp để đưa vào kế hoạch.', 'success');
            } catch (err) {
              this.showToast('Lỗi gợi ý Teambuilding', err.message, 'error');
            } finally {
              this.isGeneratingTeambuilding = false;
            }
          },

          adoptTeambuildingIdea(idea) {
            this.teambuildingPlans.unshift({
              id: Date.now(),
              date: 'Tháng tới',
              title: idea.title,
              description: idea.description,
              budget: idea.budget
            });
            this.showToast('Đã thêm vào kế hoạch!', `Đã đưa "${idea.title}" vào lịch hoạt động đội ngũ.`, 'success');
          },

          // =================================================================
          // FUNCTION 6: CHẤM CÔNG TRỰC TUYẾN 1 CHẠM (ĐỒNG BỘ F3)
          // =================================================================
          handleAttendanceAction(type) {
            const emp = this.employees.find(e => e.id === Number(this.selectedAttendanceEmpId));
            if (!emp) return;

            const now = new Date();
            const timeStr = now.toLocaleTimeString('vi-VN', { hour: '2-digit', minute: '2-digit', second: '2-digit' });
            let status = 'Đúng giờ';

            if (type === 'checkin') {
              if (this.attendanceDemoMode === 'late') {
                status = 'Đi trễ';
              } else if (this.attendanceDemoMode === 'ontime') {
                status = 'Đúng giờ';
              } else {
                const hour = now.getHours();
                const minute = now.getMinutes();
                if (this.selectedAttendanceShift.startsWith('Sáng') && (hour > 8 || (hour === 8 && minute > 5))) {
                  status = 'Đi trễ';
                } else if (this.selectedAttendanceShift.startsWith('Chiều') && (hour > 13 || (hour === 13 && minute > 5))) {
                  status = 'Đi trễ';
                } else if (this.selectedAttendanceShift.startsWith('Tối') && (hour > 18 || (hour === 18 && minute > 5))) {
                  status = 'Đi trễ';
                }
              }

              // Nếu hôm nay chưa check-in thì cộng +1 ngày công sang Function 3
              if (!emp.checkedInToday) {
                emp.checkedInToday = true;
                emp.workDays = Number(emp.workDays || 0) + 1;
              }
            } else {
              status = 'Hoàn thành ca';
            }

            this.attendanceLogs.unshift({
              id: Date.now(),
              empName: emp.name,
              type,
              shift: this.selectedAttendanceShift,
              timestamp: `${timeStr} - Hôm nay`,
              status
            });

            this.saveHrState();

            if (type === 'checkin') {
              this.showToast(
                `Check-in thành công (${status})`,
                `${emp.name} đã vào ${this.selectedAttendanceShift}. Tổng công tháng tự động cập nhật thành ${emp.workDays} ngày ở F3.`,
                status === 'Đi trễ' ? 'warning' : 'success'
              );
            } else {
              this.showToast(
                'Check-out tan ca thành công!',
                `Ghi nhận giờ tan ca của ${emp.name} lúc ${timeStr}.`,
                'success'
              );
            }
          }
        }
    };
}
</script>
'''
