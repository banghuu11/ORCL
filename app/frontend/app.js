const fmtVnd = (n) => Number(n || 0).toLocaleString("vi-VN") + " đ";

function showToast(msg, isError = false) {
  const el = document.getElementById("toast");
  el.textContent = msg;
  el.className = `fixed bottom-5 right-5 z-50 max-w-md px-4 py-3 rounded-xl shadow-lg text-sm font-medium text-white ${
    isError ? "bg-rose-600" : "bg-emerald-600"
  }`;
  el.classList.remove("hidden");
  setTimeout(() => el.classList.add("hidden"), 4500);
}

async function api(url, options = {}) {
  const res = await fetch(url, {
    headers: { "Content-Type": "application/json" },
    ...options,
  });
  const data = await res.json().catch(() => ({}));
  if (!res.ok) {
    throw new Error(data.detail || "Lỗi kết nối API");
  }
  return data;
}

function switchTab(tabName) {
  document.querySelectorAll(".tab-panel").forEach((p) => p.classList.add("hidden"));
  document.getElementById(`tab-${tabName}`).classList.remove("hidden");

  document.querySelectorAll(".tab-btn").forEach((b) => {
    const active = b.dataset.tab === tabName;
    b.className = `tab-btn px-4 py-2 rounded-lg ${
      active ? "bg-teal-600 text-white" : "text-slate-600 hover:bg-slate-100"
    }`;
  });

  if (tabName === "reports") loadReports();
}

async function loadAll() {
  try {
    const [overview, customers, pets, resources, bookings, invoices] = await Promise.all([
      api("/api/overview"),
      api("/api/customers"),
      api("/api/pets"),
      api("/api/resources"),
      api("/api/bookings"),
      api("/api/invoices"),
    ]);

    document.getElementById("dbStatus").textContent = "🟢 Đã kết nối Oracle 23ai";
    document.getElementById("kpiCustomers").textContent = overview.TONG_KHACH_HANG ?? 0;
    document.getElementById("kpiPets").textContent = overview.TONG_THU_CUNG ?? 0;
    document.getElementById("kpiBookings").textContent = overview.TONG_LICH_HEN ?? 0;
    document.getElementById("kpiRevenue").textContent = fmtVnd(overview.TONG_DOANH_THU);

    document.getElementById("overviewVehicles").innerHTML = resources.vehicles
      .map(
        (v) => `<div class="flex justify-between p-2.5 bg-slate-50 rounded-lg border">
          <span><b>${v.BIEN_SO}</b> - ${v.TEN_XE} (${v.KHU_VUC || ""})</span>
          <span class="text-xs font-semibold px-2 py-0.5 rounded ${
            v.TRANG_THAI === "AVAILABLE" ? "bg-emerald-100 text-emerald-700" : "bg-amber-100 text-amber-700"
          }">${v.TRANG_THAI}</span>
        </div>`
      )
      .join("");

    document.getElementById("overviewRooms").innerHTML = resources.rooms
      .map(
        (r) => `<div class="flex justify-between p-2.5 bg-slate-50 rounded-lg border">
          <span><b>${r.MA_PHONG_HIEN_THI}</b> (${r.LOAI_PHONG}) - Sức chứa: ${r.SUC_CHUA}</span>
          <span class="font-semibold text-teal-700">${fmtVnd(r.GIA_MOI_DEM)}/đêm</span>
        </div>`
      )
      .join("");

    document.getElementById("petOwner").innerHTML = customers
      .map((c) => `<option value="${c.MA_KH}">${c.HO_TEN} (${c.SDT})</option>`)
      .join("");

    document.getElementById("bkPet").innerHTML = pets
      .map((p) => `<option value="${p.MA_THU_CUNG}">${p.TEN_THU_CUNG} - ${p.TEN_CHU_NUOI}</option>`)
      .join("");

    document.getElementById("bkVehicle").innerHTML =
      `<option value="">-- Không chọn xe (AT_STORE) --</option>` +
      resources.vehicles
        .map((v) => `<option value="${v.MA_XE}">${v.BIEN_SO} - ${v.TEN_XE} (${v.TRANG_THAI})</option>`)
        .join("");

    document.getElementById("bkServicesList").innerHTML = resources.services
      .filter((s) => s.NHOM_DV !== "BOARDING")
      .map(
        (s) => `<label class="flex items-center gap-2">
          <input type="checkbox" name="bkService" value="${s.MA_DV}" />
          <span>${s.TEN_DV} (${fmtVnd(s.DON_GIA)})</span>
        </label>`
      )
      .join("");

    const staffOpts = resources.staff
      .map((nv) => `<option value="${nv.MA_NV}">${nv.HO_TEN} (${nv.VAI_TRO})</option>`)
      .join("");
    document.getElementById("asStaffId").innerHTML = staffOpts;
    document.getElementById("clStaffId").innerHTML = staffOpts;

    document.getElementById("bdRoomId").innerHTML = resources.rooms
      .map((r) => `<option value="${r.MA_PHONG}">${r.MA_PHONG_HIEN_THI} - ${r.LOAI_PHONG} (${fmtVnd(r.GIA_MOI_DEM)})</option>`)
      .join("");

    document.getElementById("petsTableBody").innerHTML = pets
      .map(
        (p) => `<tr>
          <td class="p-2.5 font-semibold">#${p.MA_THU_CUNG}</td>
          <td class="p-2.5 font-semibold text-teal-700">${p.TEN_THU_CUNG}</td>
          <td class="p-2.5">${p.TEN_CHU_NUOI}<br><span class="text-xs text-slate-400">${p.SDT_CHU_NUOI}</span></td>
          <td class="p-2.5">${p.LOAI} • ${p.GIONG || "-"}</td>
          <td class="p-2.5">${p.CAN_NANG_KG ?? "-"} kg</td>
          <td class="p-2.5"><code class="text-xs bg-slate-100 p-1 rounded block max-w-md truncate">${JSON.stringify(p.GHI_CHU_SUC_KHOE)}</code></td>
        </tr>`
      )
      .join("");

    document.getElementById("bookingsTableBody").innerHTML = bookings
      .map(
        (b) => `<tr>
          <td class="p-2.5 font-semibold">#${b.MA_DAT_LICH}</td>
          <td class="p-2.5"><b>${b.TEN_THU_CUNG}</b><br><span class="text-xs text-slate-500">${b.TEN_KHACH_HANG}</span></td>
          <td class="p-2.5"><span class="font-semibold">${b.LOAI_LICH}</span><br><span class="text-xs text-slate-500">${b.HINH_THUC}</span></td>
          <td class="p-2.5 text-xs">${b.BAT_DAU?.slice(0, 16).replace("T", " ")}<br>→ ${b.KET_THUC_DU_KIEN?.slice(0, 16).replace("T", " ")}</td>
          <td class="p-2.5 text-xs">${b.BIEN_SO || "Tại cơ sở"}<br>${b.DIA_CHI_PHUC_VU || ""}</td>
          <td class="p-2.5"><span class="px-2 py-0.5 rounded-full text-xs font-semibold bg-teal-50 text-teal-700">${b.TRANG_THAI}</span></td>
        </tr>`
      )
      .join("");

    document.getElementById("invoicesTableBody").innerHTML = invoices
      .map(
        (h) => `<tr>
          <td class="p-2.5 font-semibold">#${h.MA_HD}</td>
          <td class="p-2.5">#${h.MA_DAT_LICH} (${h.LOAI_LICH})</td>
          <td class="p-2.5"><b>${h.TEN_KHACH_HANG}</b><br><span class="text-xs text-slate-500">${h.TEN_THU_CUNG}</span></td>
          <td class="p-2.5">${fmtVnd(h.TIEN_DICH_VU)}</td>
          <td class="p-2.5">${fmtVnd(h.TIEN_LUU_TRU)}</td>
          <td class="p-2.5 font-bold">${fmtVnd(h.TONG_TIEN)}</td>
          <td class="p-2.5 text-emerald-700 font-semibold">${fmtVnd(h.DA_THANH_TOAN)}</td>
          <td class="p-2.5"><span class="px-2 py-0.5 rounded-full text-xs font-semibold ${
            h.TRANG_THAI === "PAID"
              ? "bg-emerald-100 text-emerald-700"
              : h.TRANG_THAI === "PARTIAL"
              ? "bg-amber-100 text-amber-700"
              : "bg-rose-100 text-rose-700"
          }">${h.TRANG_THAI}</span></td>
        </tr>`
      )
      .join("");
  } catch (err) {
    document.getElementById("dbStatus").textContent = "🔴 Lỗi kết nối Oracle";
    showToast(err.message, true);
  }
}

async function submitCustomer(e) {
  e.preventDefault();
  try {
    await api("/api/customers", {
      method: "POST",
      body: JSON.stringify({
        ho_ten: document.getElementById("custName").value,
        sdt: document.getElementById("custPhone").value,
        email: document.getElementById("custEmail").value || null,
        dia_chi: document.getElementById("custAddress").value || null,
      }),
    });
    showToast("Đã thêm khách hàng mới!");
    e.target.reset();
    loadAll();
  } catch (err) {
    showToast(err.message, true);
  }
}

async function submitPet(e) {
  e.preventDefault();
  try {
    const allergiesRaw = document.getElementById("petAllergies").value.trim();
    await api("/api/pets", {
      method: "POST",
      body: JSON.stringify({
        ma_kh: Number(document.getElementById("petOwner").value),
        ten_thu_cung: document.getElementById("petName").value,
        loai: document.getElementById("petType").value,
        giong: document.getElementById("petBreed").value || null,
        can_nang_kg: Number(document.getElementById("petWeight").value) || null,
        allergies: allergiesRaw ? allergiesRaw.split(",").map((s) => s.trim()) : [],
        temperament: document.getElementById("petTemperament").value,
      }),
    });
    showToast("Đã thêm thú cưng kèm JSON sức khỏe!");
    e.target.reset();
    loadAll();
  } catch (err) {
    showToast(err.message, true);
  }
}

async function submitBooking(e) {
  e.preventDefault();
  try {
    const checked = [...document.querySelectorAll('input[name="bkService"]:checked')].map((el) => Number(el.value));
    const xeVal = document.getElementById("bkVehicle").value;
    const res = await api("/api/bookings", {
      method: "POST",
      body: JSON.stringify({
        ma_thu_cung: Number(document.getElementById("bkPet").value),
        ma_xe: xeVal ? Number(xeVal) : null,
        loai_lich: document.getElementById("bkType").value,
        hinh_thuc: document.getElementById("bkMode").value,
        bat_dau: document.getElementById("bkStart").value,
        ket_thuc: document.getElementById("bkEnd").value,
        dia_chi_phuc_vu: document.getElementById("bkAddress").value || null,
        ghi_chu: document.getElementById("bkNote").value || null,
        service_ids: checked,
      }),
    });
    showToast(`Đã tạo lịch đặt #${res.ma_dat_lich}!`);
    loadAll();
  } catch (err) {
    showToast(err.message, true);
  }
}

async function submitStaffAssign(e) {
  e.preventDefault();
  try {
    const id = document.getElementById("asBookingId").value;
    await api(`/api/bookings/${id}/assign`, {
      method: "POST",
      body: JSON.stringify({
        ma_nv: Number(document.getElementById("asStaffId").value),
        vai_tro_trong_lich: document.getElementById("asRole").value,
      }),
    });
    showToast("Phân công nhân viên thành công!");
    loadAll();
  } catch (err) {
    showToast(err.message, true);
  }
}

async function submitBoardingRoom(e) {
  e.preventDefault();
  try {
    await api("/api/bookings/boarding", {
      method: "POST",
      body: JSON.stringify({
        ma_dat_lich: Number(document.getElementById("bdBookingId").value),
        ma_phong: Number(document.getElementById("bdRoomId").value),
        nhan_phong: document.getElementById("bdIn").value,
        tra_phong: document.getElementById("bdOut").value,
        notes: document.getElementById("bdNotes").value,
      }),
    });
    showToast("Đã gán phòng lưu trú thành công!");
    loadAll();
  } catch (err) {
    showToast(err.message, true);
  }
}

async function submitCareLog(e) {
  e.preventDefault();
  try {
    const id = document.getElementById("clBookingId").value;
    await api(`/api/bookings/${id}/care-log`, {
      method: "POST",
      body: JSON.stringify({
        ma_nv: Number(document.getElementById("clStaffId").value),
        noi_dung: document.getElementById("clContent").value,
      }),
    });
    showToast("Đã lưu nhật ký chăm sóc!");
    e.target.reset();
  } catch (err) {
    showToast(err.message, true);
  }
}

async function submitCreateInvoice(e) {
  e.preventDefault();
  try {
    const id = document.getElementById("invBookingId").value;
    const res = await api(`/api/bookings/${id}/invoice`, {
      method: "POST",
      body: JSON.stringify({
        phu_phi: Number(document.getElementById("invExtra").value || 0),
        giam_gia: Number(document.getElementById("invDiscount").value || 0),
      }),
    });
    showToast(`Đã lập hóa đơn #${res.ma_hd}!`);
    loadAll();
  } catch (err) {
    showToast(err.message, true);
  }
}

async function submitPayment(e) {
  e.preventDefault();
  try {
    const id = document.getElementById("payInvId").value;
    const res = await api(`/api/invoices/${id}/pay`, {
      method: "POST",
      body: JSON.stringify({
        so_tien: Number(document.getElementById("payAmount").value),
        phuong_thuc: document.getElementById("payMethod").value,
      }),
    });
    showToast(`Thanh toán thành công (${res.ma_giao_dich})!`);
    loadAll();
  } catch (err) {
    showToast(err.message, true);
  }
}

async function syncVectors() {
  try {
    showToast("Đang sinh embedding Vector 384 chiều...");
    const res = await api("/api/services/sync-vectors", { method: "POST" });
    showToast(`Đã đồng bộ Vector cho ${res.updated_services} dịch vụ!`);
  } catch (err) {
    showToast(err.message, true);
  }
}

async function runVectorSearch(e) {
  e.preventDefault();
  try {
    const q = document.getElementById("vectorQuery").value;
    const res = await api(`/api/services/vector-search?q=${encodeURIComponent(q)}&top_k=3`);
    document.getElementById("vectorResults").innerHTML = res.results
      .map(
        (r, idx) => `<div class="p-4 rounded-xl border border-teal-200 bg-teal-50/40 space-y-2">
          <div class="flex justify-between items-center">
            <span class="text-xs font-bold px-2 py-0.5 rounded bg-teal-600 text-white">Top ${idx + 1}</span>
            <span class="text-xs font-semibold text-indigo-700">Cosine Sim: ${r.SIMILARITY_SCORE}</span>
          </div>
          <h3 class="font-bold text-slate-800">${r.TEN_DV}</h3>
          <p class="text-xs text-slate-600">${r.MO_TA || ""}</p>
          <div class="text-sm font-bold text-emerald-700">${fmtVnd(r.DON_GIA)}</div>
        </div>`
      )
      .join("");
  } catch (err) {
    showToast(err.message, true);
  }
}

async function loadReports() {
  try {
    const rep = await api("/api/reports");
    document.getElementById("repRevenueBody").innerHTML = rep.monthly_revenue
      .map(
        (r) => `<tr>
          <td class="p-2 font-semibold">${r.THANG}</td>
          <td class="p-2">${r.SO_HOA_DON}</td>
          <td class="p-2 font-semibold">${fmtVnd(r.DOANH_THU)}</td>
          <td class="p-2 text-emerald-700">${fmtVnd(r.DOANH_THU_LUY_KE)}</td>
          <td class="p-2">#${r.XEP_HANG_THANG}</td>
        </tr>`
      )
      .join("");

    document.getElementById("repServicesBody").innerHTML = rep.service_ranking
      .map(
        (s) => `<tr>
          <td class="p-2 font-semibold">${s.TEN_DV}</td>
          <td class="p-2">${s.TONG_LUOT}</td>
          <td class="p-2">${fmtVnd(s.TONG_DOANH_THU)}</td>
          <td class="p-2">${s.TY_TRONG_PHAN_TRAM ?? 0}%</td>
          <td class="p-2">#${s.HANG_DOANH_THU}</td>
        </tr>`
      )
      .join("");

    document.getElementById("repGraphBody").innerHTML = rep.graph_relations
      .map(
        (g) => `<tr>
          <td class="p-2.5 font-semibold">${g.KHACH_HANG}</td>
          <td class="p-2.5">${g.THU_CUNG}</td>
          <td class="p-2.5">#${g.MA_LICH}</td>
          <td class="p-2.5">${g.LOAI_LICH}</td>
          <td class="p-2.5 text-indigo-700 font-semibold">${g.NHAN_VIEN}</td>
          <td class="p-2.5">${g.VAI_TRO}</td>
        </tr>`
      )
      .join("");
  } catch (err) {
    showToast(err.message, true);
  }
}

loadAll();
