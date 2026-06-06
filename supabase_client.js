// Inisialisasi Supabase SDK
const SUPABASE_URL = 'https://ekwbmijbtupvergjsrbk.supabase.co';
const SUPABASE_ANON_KEY = 'sb_publishable_s_lAk-vApxESER5ykYPd6A_jHZO6zRy';

// Override the global supabase namespace with the initialized client instance
// This prevents 'Cannot read properties of undefined (reading 'signUp')' errors 
// when other scripts try to access the uninitialized global namespace.
window.supabase = window.supabase.createClient(SUPABASE_URL, SUPABASE_ANON_KEY);

// Helper function untuk user session (optional fallback if needed)
async function getSupabaseUser() {
    const { data: { user }, error } = await supabase.auth.getUser();
    if (error) {
        console.warn("Supabase auth error:", error.message);
        return null;
    }
    return user;
}

// Variable global untuk mencegah multiple subscription
let isRealtimeInitialized = false;

async function initRealtimeSync() {
    if (isRealtimeInitialized) return;
    
    const user = await getSupabaseUser();
    if (!user) return;

    isRealtimeInitialized = true;
    console.log("Radar Real-Time Supabase Dihidupkan... 🟢");

    // 1. Profil (Risk, Balance, dll)
    supabase.channel('public:profiles')
        .on('postgres_changes', { event: '*', schema: 'public', table: 'profiles', filter: `id=eq.${user.id}` }, payload => {
            console.log("⚡ Real-time Update Profil:", payload.new);
            
            // Perbarui localStorage supabase_ready_profile
            let profile = JSON.parse(localStorage.getItem('supabase_ready_profile')) || {};
            profile = { ...profile, ...payload.new };
            localStorage.setItem('supabase_ready_profile', JSON.stringify(profile));

            // Sinkronkan ke globalPrefs (Digunakan oleh Kalkulator)
            let prefs = JSON.parse(localStorage.getItem("globalPrefs")) || { tf: "", balance: "", risk: "", rr: 2, isBalanceLocked: false, isRiskLocked: false, isRrLocked: false };
            if (payload.new.default_risk_pct !== undefined) prefs.risk = payload.new.default_risk_pct;
            if (payload.new.default_balance !== undefined) prefs.balance = payload.new.default_balance;
            if (payload.new.default_rr_ratio !== undefined) prefs.rr = payload.new.default_rr_ratio;
            localStorage.setItem("globalPrefs", JSON.stringify(prefs));

            // Trigger UI update
            const ppRisk = document.getElementById('ppInputRiskTrade');
            const gRisk = document.getElementById('globalRisk');
            if (ppRisk && payload.new.default_risk_pct !== undefined) ppRisk.value = payload.new.default_risk_pct;
            if (gRisk && payload.new.default_risk_pct !== undefined) gRisk.value = payload.new.default_risk_pct;

            if (typeof window.syncMasterToChildren === "function") {
                window.syncMasterToChildren();
            }
            if (typeof renderRiskManagementTable === "function") {
                renderRiskManagementTable();
            }
            if (typeof hydrateDataFromSupabase === "function") {
               hydrateDataFromSupabase(); 
            } else if (typeof window.hydrateDataFromSupabase === "function") {
               window.hydrateDataFromSupabase(); 
            }
        }).subscribe();

    // 2. Trade Plans
    supabase.channel('public:trade_plans')
        .on('postgres_changes', { event: '*', schema: 'public', table: 'trade_plans', filter: `user_id=eq.${user.id}` }, payload => {
            console.log("⚡ Real-time Update Trade Plans:", payload.new);
            if (typeof window.loadTradePlansFromSupabase === "function") {
                window.loadTradePlansFromSupabase();
            }
        }).subscribe();

    // 3. Custom Assets
    supabase.channel('public:custom_assets')
        .on('postgres_changes', { event: '*', schema: 'public', table: 'custom_assets', filter: `user_id=eq.${user.id}` }, payload => {
            console.log("⚡ Real-time Update Custom Assets:", payload.new);
            if (typeof hydrateDataFromSupabase === "function") {
                hydrateDataFromSupabase();
            } else if (typeof window.hydrateDataFromSupabase === "function") {
                window.hydrateDataFromSupabase(); // Fallback if bundled
            }
        }).subscribe();

    // 🚀 INITIAL DATA FETCH: Tarik seluruh data yang sudah ada di Database saat Login / Refresh
    setTimeout(() => {
        console.log("Menarik data awal dari Supabase (Initial Fetch)...");
        if (typeof hydrateDataFromSupabase === "function") {
            hydrateDataFromSupabase(); 
        } else if (typeof window.hydrateDataFromSupabase === "function") {
            window.hydrateDataFromSupabase();
        }
        if (typeof window.loadTradePlansFromSupabase === "function") {
            window.loadTradePlansFromSupabase();
        }
    }, 500); // Beri jeda 0.5 detik agar DOM / Tabel siap
}
