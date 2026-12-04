'use strict';
// 使い方動画をまたいで、再生は常に1本だけにする
(function(){
  document.addEventListener('play',function(e){
    var t=e.target; if(!t||t.tagName!=='VIDEO') return;
    document.querySelectorAll('video').forEach(function(o){ if(o!==t&&!o.paused) o.pause(); });
  },true);
})();
