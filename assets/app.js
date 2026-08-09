// 时间创作家 · 独立页面共享交互
(function(){
  // 通用跳转（底部导航 / 引导主按钮 / 返回）
  document.querySelectorAll('[data-href]').forEach(function(el){
    el.addEventListener('click', function(e){
      e.preventDefault();
      var h = el.getAttribute('data-href');
      if(h && h !== '#') location.href = h;
    });
  });
  // 开关
  document.querySelectorAll('.tog').forEach(function(t){
    t.addEventListener('click', function(){ t.classList.toggle('on'); });
  });
  // 复选框
  document.querySelectorAll('.cbx').forEach(function(c){
    c.addEventListener('click', function(){ c.classList.toggle('on'); });
  });
  // 单选
  document.querySelectorAll('.rad').forEach(function(r){
    r.addEventListener('click', function(){
      var p = r.parentElement;
      p.querySelectorAll('.rad').forEach(function(x){ x.classList.remove('on'); });
      r.classList.add('on');
    });
  });
  // 分段控件
  document.querySelectorAll('.seg').forEach(function(s){
    s.querySelectorAll(':scope > div').forEach(function(d){
      d.addEventListener('click', function(){
        s.querySelectorAll(':scope > div').forEach(function(x){ x.classList.remove('on'); });
        d.classList.add('on');
      });
    });
  });
  // 底部弹层：关闭（遮罩 / 取消）
  document.querySelectorAll('[data-close-sheet]').forEach(function(el){
    el.addEventListener('click', function(e){
      e.preventDefault();
      var phone = el.closest('.phone'); if(!phone) return;
      var sm = phone.querySelector('.sheetmask'), sh = phone.querySelector('.sheet');
      if(sm) sm.classList.add('hidden'); if(sh) sh.classList.add('hidden');
    });
  });
  // 底部弹层：打开（带 data-open-sheet 的入口）
  document.querySelectorAll('[data-open-sheet]').forEach(function(el){
    el.addEventListener('click', function(e){
      e.preventDefault();
      var phone = el.closest('.phone'); if(!phone) return;
      var sm = phone.querySelector('.sheetmask'), sh = phone.querySelector('.sheet');
      if(sm) sm.classList.remove('hidden'); if(sh) sh.classList.remove('hidden');
    });
  });
})();
