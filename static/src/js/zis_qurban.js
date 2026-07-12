window.onload = function () {
	$('#distribusi_div').hide();
	$('#program_penyaluran_div').hide();
    $('#program_qurban_div').hide();
    $('#program_qurban_div_text').hide();
    $('#jenis_kurban_div').hide();
    $('#wilayah_div').hide();
    $('#wilayah_qurban_div').hide();
    $('#wilayah_div_line').hide();
    $('#jumlah_paket_div').hide();
    $('#distribusi_qurban_div').show();
    $('#jenis_kurban_div').show();


    function get(name){
      var url = window.location.search;
      var num = url.search(name);
      var namel = name.length;
      var frontlength = namel+num+1; //length of everything before the value 
      var front = url.substring(0, frontlength);  
      url = url.replace(front, "");  
      num = url.search("&");

     if(num>=0) return url.substr(0,num); 
     if(num<0)  return url;             
    }

    var name_a = get('name');
	
    function formReset() {
        document.getElementById("form_pemberian_donasi").reset();
    }
    
    document.getElementById("nama").addEventListener('change', doAtasNama);
    function doAtasNama(){
        var s = this.value;
        var x = document.getElementById("atas_nama");
        x.value = s;
    }
    
    $('#akad_donasi input[type=radio]').change(function(){
	      a = $(this).val()
        var id_qurban = document.getElementById('product_qurban');
        var nominal = document.getElementById("nominal");
        // x1:zakat,x2:infaq,x3:wakaf,x4:qurban
        if (a == "Qurban"){
            $('#distribusi_div').hide();
            $('#distribusi_qurban_div').show();
            $('#program_penyaluran_div').hide();
            $('#program_penyaluran_div_text').hide();
            $('#wilayah_div').hide();
            $('#wilayah_qurban_div').hide();
            $('#wilayah_div_line').hide();
            $('#jenis_kurban_div').show();
            $('#program_qurban_div').hide();
            $('#program_qurban_div_text').show();
            id_qurban.value = "";
            nominal.readOnly = false;
            nominal.value = 0;
        }
      })

    
    document.getElementsByName("distribusi")[0].addEventListener('change', doProgramPenyaluran);
    function doProgramPenyaluran(){

        var x = document.getElementById("program_penyaluran_div");
        var x2 = document.getElementById("program_penyaluran_div_text");
        var x3 = document.getElementById("wilayah_div");
        var x4 = document.getElementById("program_qurban_div");
        var x5 = document.getElementById("program_qurban_div_text");
        var x6 = document.getElementById("wilayah_div_line");
        var s = this.value;
        var pos = s.lastIndexOf("Manual");

        if (( pos === -1) || (this.value === "")) {
            x.style.display = "none";
            x2.style.display = "block";
            x3.style.display = "none";
            x4.style.display = "none";
            x5.style.display = "none";
            x6.style.display = "none";
        } else {
            x.style.display = "block";
            x2.style.display = "none";
            x3.style.display = "block";
            x4.style.display = "none";
            x5.style.display = "none";
            x6.style.display = "none";
        }
    }

    document.getElementsByName("distribusi_qurban")[0].addEventListener('change', doProgramPenyaluranqurban);
    function doProgramPenyaluranqurban(){

        var x = document.getElementById("program_penyaluran_div");
        var x2 = document.getElementById("program_penyaluran_div_text");
        var x3 = document.getElementById("wilayah_div");
        var x4 = document.getElementById("program_qurban_div");
        var x5 = document.getElementById("program_qurban_div_text");
        var x6 = document.getElementById("wilayah_qurban_div");
        var x7 = document.getElementById("wilayah_div_line");
        var s = this.value;
        var pos = s.lastIndexOf("Manual");

        if (( pos === -1) || (this.value === "")) {
            x.style.display = "none";
            x2.style.display = "none";
            x3.style.display = "none";
            x4.style.display = "none";
            x5.style.display = "block";
            x6.style.display = "none";
            x7.style.display = "none";
        } else {
            x.style.display = "none";
            x2.style.display = "none";
            x3.style.display = "none";
            x4.style.display = "block";
            x5.style.display = "none";
            x6.style.display = "block";
            x7.style.display = "block";
        }
    }

    
    document.getElementsByName("metoda_pembayaran")[0].addEventListener('change', doBankTujuan);
    function doBankTujuan(){
        var s = this.value;
        var pos_tunai           = s.lastIndexOf("Tunai");
        var pos_transfer        = s.lastIndexOf("Transfer");
        var pos_virtual_account = s.lastIndexOf("Virtual Account");
        var x = document.getElementById("bank_tujuan_div");
        
        var pos_jemput_zakat    = s.lastIndexOf("Jemput Donasi");
        var y = document.getElementById("jemput_donasi_div");
        
        if (this.value === "") {
            x.style.display = "none";
            y.style.display = "none";
        } else if (pos_tunai != -1) {
            x.style.display = "none";
            y.style.display = "none";
        } else if ( pos_transfer != -1) {
            x.style.display = "block";
            y.style.display = "none";
        } else if ( pos_virtual_account != -1) {
            x.style.display = "block";
            y.style.display = "none";
        } else if ( pos_jemput_zakat != -1) {
            x.style.display = "none";
            y.style.display = "block";
        }
    }
    
    document.getElementById("wilayah").addEventListener('change', dowilayah);
    function dowilayah(){
        var a = this.value;
        var n = document.getElementById("num").value;
        n = parseInt(n)
    	c = 1
        while (c <= n ){
        	wily = 'wil'+c
        	program = 'program'+c
        	// w = 'w'+c
        	var w = document.getElementById(wily).value;
      
        	// w_div = 'w_div'+c
        	// var w_div = document.getElementById(w);
        	
        	program_all_div = '#'+program;
        	$(program_all_div).show();
        	if (a) {
	        	if (a != w ){
		            $(program_all_div).hide();
	        	}
        	}
        	c = c+1;
        }
        $('#program_penyaluran_div_text').hide();
        $('#program_penyaluran_div').hide();
        $('#program_penyaluran_div').show();
        $('#program_qurban_div').hide();
        $('#program_qurban_div_text').hide();
    }

    document.getElementById("wilayah_qurban").addEventListener('change', dowilayahqurban);
    function dowilayahqurban(){
        var a = this.value;
        var n = document.getElementById("numq").value;
        n = parseInt(n)
        c = 1

        while (c <= n ){
            wily = 'wilq'+c
            program = 'programq'+c
            var w = document.getElementById(wily).value;
            
            // console.log('xxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxx',a,w)
            program_all_div = '#'+program;
            $(program_all_div).show();
            if (a) {
                if (a != w ){
                    $(program_all_div).hide();
                }
            }
            c = c+1;
        }

        var m = document.getElementById("numm").value;
        m = parseInt(m)
        d = 1


        while (d <= m ){
            kabn = 'kabn'+d
            var k = document.getElementById(kabn).value;
            
            // console.log('xxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxx',k,kabn)
            kabn_all_div = '#'+kabn;
            $(kabn_all_div).show();
            if (a) {
                if (a != k ){
                    $(kabn_all_div).hide();
                }
            }
            d = d+1;
        }

        $('#program_penyaluran_div_text').hide();
        $('#program_penyaluran_div').hide();
        $('#program_qurban_div_text').hide();
        $('#program_qurban_div').hide();
        $('#program_qurban_div').show();
    }


    $('input[type=radio][name=product_qurban]').change(function() {
        b = $(this).val()
        var x = document.getElementById("jumlah_kurban");
        var nominal = document.getElementById("nominal");
        var d = document.getElementById("jumlah_paket").value;
        
        if (b > 0){
            x.value = 1;
            nominal.readOnly = true;
            q_price = 'q_price'+b
            var q = document.getElementById(q_price).value;
            nominal.value = q * 1 +(d*250000); 
        }else{
            x.value = 0;
            nominal.value = 0;
            nominal.readOnly = false;
        }
    });



    // document.getElementById("product_qurban").addEventListener('change', doproduct_kurban);
    // function doproduct_kurban(){
    //     var b = this.value;
    //     var x = document.getElementById("jumlah_kurban");
    //     var nominal = document.getElementById("nominal");
    //     var d = document.getElementById("jumlah_paket").value;
        
    //     if (b > 0){
    //         x.value = 1;
    //         nominal.readOnly = true;
    //         q_price = 'q_price'+b
    //         var q = document.getElementById(q_price).value;
    //         nominal.value = q * 1 +(d*250000); 
    //     }else{
    //         x.value = 0;
    //         nominal.value = 0;
    //         nominal.readOnly = false;
    //     }
    // }

    document.getElementById("jumlah_kurban").addEventListener('change', dojumlah_kurban);
    function dojumlah_kurban(){
        var c = this.value;
        var d = document.getElementById("jumlah_paket").value;

        // var id_qurban = document.getElementById('product_qurban').value;
        var id_qurban = $("input[type=radio][name='product_qurban']:checked").val();
        qurb = 'q_price'+ id_qurban
        var q = document.getElementById(qurb).value;

        var nominal = document.getElementById("nominal");

        nominal.value = q * c + (d * 250000);
    }


    document.querySelector('#kado_idul_adha').addEventListener('change', changeHandler);
    function changeHandler(){
        var c = document.getElementById("jumlah_kurban").value;
        var d = document.getElementById("jumlah_paket");

        // var id_qurban = document.getElementById('product_qurban').value;
        var id_qurban = $("input[type=radio][name='product_qurban']:checked").val();
        if (id_qurban) {
                qurb = 'q_price'+ id_qurban
                q = document.getElementById(qurb).value;
            }

        var nominal = document.getElementById("nominal");

        if(kado_idul_adha.checked){
            $('#jumlah_paket_div').show();
            d.value = 1;
            if (c && q){ 
                nominal.value = q * c + (1 * 250000);
            }else{
                nominal.value = 1 * 250000;
            }
        }else{
            $('#jumlah_paket_div').hide();
            d.value = 0;
            if (c && q){ 
                nominal.value = q * c;
            }else{
                nominal.value = 0 * 250000;
            }
        }
    }

    document.getElementById("jumlah_paket").addEventListener('change', dojumlah_paket);
    function dojumlah_paket(){
        var d = this.value;

        var c = document.getElementById("jumlah_kurban").value;

        // var id_qurban = document.getElementById('product_qurban').value;
        var id_qurban = $("input[type=radio][name='product_qurban']:checked").val();
        if (id_qurban){
                qurb = 'q_price'+ id_qurban
                var q = document.getElementById(qurb).value;
            }

        var nominal = document.getElementById("nominal");
        if (c && q){ 
            nominal.value = q * c + (d * 250000);
        }else{
            nominal.value = d * 250000;
        }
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

