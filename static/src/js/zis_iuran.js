window.onload = function () {
    document.getElementById("kam").addEventListener('change', dokam);
    function dokam(){
        var k = this.value;
        var nama = document.getElementById("nama");
        var email = document.getElementById("email");
        var telepon = document.getElementById("telepon");

        var wilayah = document.getElementById("wilayah");
        document.getElementById("daerah").options.length = 0;
        var daerah = document.getElementById("daerah");
        
        var cabang = document.getElementById("cabang");
        var rating = document.getElementById("rating");
        var pos = document.getElementById("posisi");
        var tip = document.getElementById("tipe");
        var waj = document.getElementById("base_iwa");
        var inf = document.getElementById("base_ifa");

        var request1 = new XMLHttpRequest()
        request1.open('GET', '/iuran/wilayah_ktam_api?kam='+k+'&token=eferewr32432dfdsfdsfs321321', true)
        request1.onload = function() {
          var data = JSON.parse(this.response)
          if (request1.status >= 200 && request1.status < 400) {
            data.forEach(row => {
                wilayah.value = row.id
            })
          } else {
            console.log('error')
          }
        }

        request1.send()

        var request2 = new XMLHttpRequest()
        request2.open('GET', '/iuran/daerah_ktam_api?kam='+k+'&token=eferewr32432dfdsfdsfs321321', true)
        request2.onload = function() {
          var data = JSON.parse(this.response)
          if (request2.status >= 200 && request2.status < 400) {
            data.forEach(row => {
                var opt = document.createElement('option');
                opt.appendChild( document.createTextNode(row.name) );
                opt.value = row.id; 
                daerah.appendChild(opt); 
            })
          } else {
            console.log('error')
          }
        }

        request2.send()


        var request = new XMLHttpRequest()
        request.open('GET', '/iuran/anggota_api?kam='+k+'&token=eferewr32432dfdsfdsfs321321', true)
        request.onload = function() {
          var data = JSON.parse(this.response)
          if (request.status >= 200 && request.status < 400) {
            data.forEach(row => {
                // console.log(row.name)
                nama.value = row.name
                email.value = row.email
                telepon.value = row.telepon
                wilayah.value = row.wilayah

                var opt = document.createElement('option');
                opt.appendChild( document.createTextNode(row.daerah_nm) );
                opt.value = row.daerah; 
                daerah.appendChild(opt); 

                cabang.value = row.cabang
                rating.value = row.rating

                pos.value = row.function
                tip.value = row.tipe
                waj.value = row.wajib
                inf.value = row.infaq

            })
          } else {
            console.log('error')
          }
        }

        request.send()
    }

    document.querySelector('#pam_select').addEventListener('change', changeHandler);
    function changeHandler(){
        var p_val = document.getElementById("pam_val").value;
        var p = document.getElementById("pam");

        if(pam_select.checked){
            p.value = parseFloat(p_val);
            var pos = document.getElementById("posisi").value;
            var tip = document.getElementById("tipe").value;
            var val_pos = document.getElementById(pos).value;
            var val_tip = document.getElementById(tip).value;
            var jml_bulan = document.getElementById("jml_bulan").value;
            var nominal = document.getElementById("nominal");
            nominal.value = ((parseFloat(val_tip) + parseFloat(val_pos)) * parseFloat(jml_bulan)) + parseFloat(p_val);

        }else{
            p.value = 0;
            var pos = document.getElementById("posisi").value;
            var tip = document.getElementById("tipe").value;
            var val_pos = document.getElementById(pos).value;
            var val_tip = document.getElementById(tip).value;
            var jml_bulan = document.getElementById("jml_bulan").value;
            var nominal = document.getElementById("nominal");
            nominal.value = ((parseFloat(val_tip) + parseFloat(val_pos)) * parseFloat(jml_bulan));
        }
    }

    document.getElementById("posisi").addEventListener('change', doposisi);
    function doposisi(){
        var p = this.value;
        var pos = document.getElementById(p).value;
        var jml_bulan = document.getElementById("jml_bulan").value;
        var base_iwa = document.getElementById("base_iwa");
        base_iwa.value = pos
        var nominal_p = document.getElementById("iwa");
        nominal_p.value = pos * jml_bulan;

        var pam = document.getElementById("pam").value;

        var tip = document.getElementById("tipe").value;
        var val_tip = document.getElementById(tip).value;
        var nominal = document.getElementById("nominal");
        nominal.value = ((parseFloat(pos)+parseFloat(val_tip)) * parseFloat(jml_bulan)) + parseFloat(pam);
    }

    document.getElementById("tipe").addEventListener('change', dotipe);
    function dotipe(){
        var t = this.value;
        var tip = document.getElementById(t).value;
        var jml_bulan = document.getElementById("jml_bulan").value;
        var base_ifa = document.getElementById("base_ifa");
        base_ifa.value = tip
        var nominal_t = document.getElementById("ifa");
        nominal_t.value = tip * jml_bulan;

        var pam = document.getElementById("pam").value;

        var pos = document.getElementById("posisi").value;
        var val_pos = document.getElementById(pos).value;
        var nominal = document.getElementById("nominal");
        nominal.value = ((parseFloat(tip)+parseFloat(val_pos)) * parseFloat(jml_bulan)) + parseFloat(pam);
    }

    document.getElementById("jml_bulan").addEventListener('change', dojml_bulan);
    function dojml_bulan(){
        var b = this.value;
        var pos = document.getElementById("posisi").value;
        var tip = document.getElementById("tipe").value;
        var val_pos = document.getElementById(pos).value;
        var val_tip = document.getElementById(tip).value;
        var nominal_p = document.getElementById("iwa");
        var nominal_t = document.getElementById("ifa");
        nominal_p.value = val_pos * b;
        nominal_t.value = val_tip * b;

        var pam = document.getElementById("pam").value;

        var nominal = document.getElementById("nominal");
        nominal.value = ((parseFloat(val_tip) + parseFloat(val_pos)) * parseFloat(b)) + parseFloat(pam);
    }

    document.getElementById("base_ifa").addEventListener('change', dobase_ifa);
    function dobase_ifa(){
        var b_ifa = this.value;

        var pos = document.getElementById("posisi").value;
        var val_pos = document.getElementById(pos).value;
        var b = document.getElementById("jml_bulan").value;
        var nominal_t = document.getElementById("ifa");

        nominal_t.value = b_ifa * b;

        var pam = document.getElementById("pam").value;

        var nominal = document.getElementById("nominal");
        nominal.value = ((parseFloat(b_ifa) + parseFloat(val_pos)) * parseFloat(b)) + parseFloat(pam);
    }


    document.getElementById("wilayah").addEventListener('change', dowilayah);
    function dowilayah(){
        var w = this.value;
        document.getElementById("daerah").options.length = 0;
        var sel = document.getElementById('daerah');

        var request = new XMLHttpRequest()
        request.open('GET', '/iuran/daerah_api?wilayah_id='+w+'&token=eferewr32432dfdsfdsfs321321', true)
        request.onload = function() {
          var data = JSON.parse(this.response)
          if (request.status >= 200 && request.status < 400) {
            data.forEach(row => {
                var opt = document.createElement('option');
                opt.appendChild( document.createTextNode(row.name) );
                opt.value = row.id; 
                sel.appendChild(opt); 
            })
          } else {
            console.log('error')
          }
        }

        request.send()

    }

    document.getElementsByName("metoda_pembayaran")[0].addEventListener('change', doBankTujuan);
    function doBankTujuan(){
        var m = this.value;
        var akd = $('#akad_donasi input[type=radio]:checked').val();
        // console.log('xxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxx',m)

        document.getElementById("bank_tujuan").options.length = 0;
        var sel = document.getElementById('bank_tujuan');
        var request = new XMLHttpRequest()
        request.open('GET', '/iuran/bank_tujuan_api?metoda_id='+m+'&akad_nm='+akd+'&token=pkoioie033433', true)
        request.onload = function() {
          var data = JSON.parse(this.response)
          if (request.status >= 200 && request.status < 400) {
            data.forEach(row => {
                var opt = document.createElement('option');
                opt.appendChild( document.createTextNode(row.name) );
                opt.value = row.id; 
                sel.appendChild(opt); 
            })
          } else {
            console.log('error')
          }
        }

        request.send()
    }

    function formReset() {
        document.getElementById("form_member").reset();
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

