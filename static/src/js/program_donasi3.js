window.onload = function () {
    $('#jumlah_paket_div').hide();


    // document.getElementById("jumlah_kurban").addEventListener('change', dojumlah_kurban);
    // function dojumlah_kurban(){
    //     var c = this.value;
    //     var d = document.getElementById("jumlah_paket").value;
    //     var q = document.getElementById("hargahewan").value;
    //     var nominal = document.getElementById("nominal");

    //     nominal.value = q * c + (d * 250000);
    // }

    // document.querySelector('#kado_idul_adha').addEventListener('change', changeHandler);
    // function changeHandler(){
    //     var c = document.getElementById("jumlah_kurban").value;
    //     var d = document.getElementById("jumlah_paket");
    //     var q = document.getElementById("hargahewan").value;
    //     var nominal = document.getElementById("nominal");

    //     if(kado_idul_adha.checked){
    //         $('#jumlah_paket_div').show();
    //         d.value = 1;
    //         if (c && q){ 
    //             nominal.value = q * c + (1 * 250000);
    //         }else{
    //             nominal.value = 1 * 250000;
    //         }
    //     }else{
    //         $('#jumlah_paket_div').hide();
    //         d.value = 0;
    //         if (c && q){ 
    //             nominal.value = q * c;
    //         }else{
    //             nominal.value = 0 * 250000;
    //         }
    //     }
    // }

    // document.getElementById("jumlah_paket").addEventListener('change', dojumlah_paket);
    // function dojumlah_paket(){
    //     var d = this.value;
    //     var c = document.getElementById("jumlah_kurban").value;
    //     var q = document.getElementById("hargahewan").value;
    //     var nominal = document.getElementById("nominal");
    //     if (c && q){ 
    //         nominal.value = q * c + (d * 250000);
    //     }else{
    //         nominal.value = d * 250000;
    //     }
    // }

    document.getElementById("nama").addEventListener('change', doAtasNama);
    function doAtasNama(){
        var s = this.value;
        var x = document.getElementById("atas_nama");
        x.value = s;
    }

    document.getElementById("email_wa").addEventListener('change', doEmail_WA);
    function doEmail_WA(){
        var w = this.value;
        var e = document.getElementById("email");
        var t = document.getElementById("telepon");
        e.value = w;
        t.value = w;
    }

    document.getElementsByName("metoda_pembayaran")[0].addEventListener('change', doBankTujuan);
    function doBankTujuan(){
        var m = this.value;
        var akd = $('#akad_donasi input[type=radio]:checked').val();
        // console.log('xxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxx_akad',m,akd)

        document.getElementById("bank_tujuan").options.length = 0;
        var sel = document.getElementById('bank_tujuan');
        
        var request = new XMLHttpRequest()
        request.open('GET', '/bank_tujuan_api?metoda_id='+m+'&akad_nm='+akd+'&token=pkoioie033433', true)
        request.onload = function() {
          var data = JSON.parse(this.response)
          if (request.status >= 200 && request.status < 400) {
            data.forEach(row => {
                var opt = document.createElement('option');
                opt.appendChild( document.createTextNode(row.name));
                opt.value = row.id; 
                sel.appendChild(opt); 
            })
          } else {
            console.log('error')
          }
        }

        request.send()
    }

    document.getElementById("nominal1").addEventListener('change', donominal1);
    function donominal1(){
        var n = document.getElementById("nominal");
        var a = document.getElementById("nominal1").value;
        n.value = a
    }
    document.getElementById("nominal2").addEventListener('change', donominal2);
    function donominal2(){
        var n = document.getElementById("nominal");
        var b = document.getElementById("nominal2").value;
        n.value = b
    }
    document.getElementById("nominal3").addEventListener('change', donominal3);
    function donominal3(){
        var n = document.getElementById("nominal");
        var c = document.getElementById("nominal3").value;
        n.value = c
    }
    document.getElementById("nominal4").addEventListener('change', donominal4);
    function donominal4(){
        var n = document.getElementById("nominal");
        var d = document.getElementById("nominal4").value;
        n.value = d
    }

  //==========================scroll menu======================================================================================    

    
    // var $header = $('div.navbar.navbar-default.navbar-static-top'),
    // logo = $('.navbar-brand.logo'),
    // is_dark = $header.hasClass('dark'),
    // is_transparent = $header.hasClass('transparent'),
    // fixedClass = is_transparent ? 'dark-fixed' : 'fixed',
    // header_height = $header.outerHeight(),
    // headerTopOffset = $header.offset().top,
    // headerBottomPos = headerTopOffset + header_height,
    // AdminBar = $('#oe_main_menu_navbar'),
    // hAdminBar = 0,
    // wlogo = logo.width(),
    // wlogoimg = logo.find('img').width();

    // if($header.length){
    // var header_sticky_scroll = function(){
    //     /*if( $(window).width() < 768 ){
    //         return;
    //     }*/
    //     if( ! $header.hasClass('skin2') ){
    //         logo.width( wlogo );
    //     }
    //     if( $(window).scrollTop() > headerBottomPos){
    //     	var top = hAdminBar;
    //         if( !$header.hasClass(fixedClass)){
    //             $header.hide().height('')
    //             .addClass(fixedClass)
    //             .css({
    //                 top : - header_height,
    //                 display: 'block',
    //                 backgroundColor: ! is_transparent ? $header.css('backgroundColor') : '',
    //                 backgroundImage: ! is_transparent ? $header.css('backgroundImage') : ''
    //             })
    //             .delay(500)
    //             .animate({ top: top }, 500, function(){
    //                 if (is_transparent) $header.removeClass('transparent');
    //                 if (is_dark) $header.removeClass('dark');
    //             });
    //             logo.find('img').css({
    //                 width : wlogoimg * 0.8,
    //                 height: 'auto'
    //             });
    //         }
    //     }else if($(window).scrollTop() <= headerTopOffset) {
    //         logo.find('img').css({ width: wlogoimg });
    //         $header.stop().removeClass( fixedClass )
    //             .css({
    //                 top: 0,
    //                 height: header_height
    //             })
    //             .show();
    //         setTimeout(function(){$header.height('');}, 400);
    //     }
    // }
    // $(window).on('scroll', header_sticky_scroll);
    // }

    //================================================================================================================    
    
    
    
    
    
    
    
    
    
    
    
    
    
}

