document.addEventListener("DOMContentLoaded", function () {
  const form = document.getElementById("searchForm");
  const keywordInput = document.getElementById("keyword");
  const matchedList = document.getElementById("matchedList");
  const similarList = document.getElementById("similarList");
  const pagination = document.getElementById("pagination");
  const historyList = document.getElementById("searchHistory");

  let matchedData = [];
  let currentPage = 1;
  const itemsPerPage = 10;
  const maxPageButtons = 5;

  form.addEventListener("submit", async function (e) {
    e.preventDefault();

    const query = keywordInput.value.trim();
    if (!query) return;

    matchedList.innerHTML = "<li>불러오는 중...</li>";
    similarList.innerHTML = "";
    pagination.innerHTML = "";
    historyList.innerHTML = "";

    try {
      const response = await fetch(`http://localhost:8000/search?query=${encodeURIComponent(query)}`);
      const data = await response.json();

      matchedData = data.matched;
      currentPage = 1;
      renderMatchedPage(currentPage);

      if (data.similar.length > 0) {
        data.similar.forEach((notice) => {
          const li = document.createElement("li");
          li.textContent = `${notice.title} (${notice.date})`;
          similarList.appendChild(li);
        });
      }

      if (data.history && Array.isArray(data.history)) {
        data.history.forEach((keyword) => {
          const li = document.createElement("li");
          li.textContent = keyword;
          historyList.appendChild(li);
        });
      }
    } catch (err) {
      matchedList.innerHTML = "<li>오류가 발생했습니다. 서버가 실행 중인지 확인하세요.</li>";
      console.error(err);
    }
  });

  function renderMatchedPage(page) {
    matchedList.innerHTML = "";
    pagination.innerHTML = "";

    const start = (page - 1) * itemsPerPage;
    const end = start + itemsPerPage;
    const pagedItems = matchedData.slice(start, end);

    if (pagedItems.length === 0) {
      matchedList.innerHTML = "<li>해당 키워드를 포함하는 공지가 없습니다.</li>";
      return;
    }

    pagedItems.forEach((notice) => {
      const li = document.createElement("li");
      li.textContent = `${notice.title} (${notice.date})`;
      matchedList.appendChild(li);
    });

    renderPagination(page);
  }

  function renderPagination(current) {
    const totalPages = Math.ceil(matchedData.length / itemsPerPage);
    const startPage = Math.floor((current - 1) / maxPageButtons) * maxPageButtons + 1;
    const endPage = Math.min(startPage + maxPageButtons - 1, totalPages);

    if (startPage > 1) {
      const prevBtn = document.createElement("button");
      prevBtn.textContent = "<";
      prevBtn.onclick = () => {
        currentPage = startPage - 1;
        renderMatchedPage(currentPage);
      };
      pagination.appendChild(prevBtn);
    }

    for (let i = startPage; i <= endPage; i++) {
      const btn = document.createElement("button");
      btn.textContent = i;
      btn.className = (i === current) ? "active" : "";
      btn.onclick = () => {
        currentPage = i;
        renderMatchedPage(i);
      };
      pagination.appendChild(btn);
    }

    if (endPage < totalPages) {
      const nextBtn = document.createElement("button");
      nextBtn.textContent = ">";
      nextBtn.onclick = () => {
        currentPage = endPage + 1;
        renderMatchedPage(currentPage);
      };
      pagination.appendChild(nextBtn);
    }
  }
});
