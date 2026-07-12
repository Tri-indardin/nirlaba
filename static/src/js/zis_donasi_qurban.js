window.onload = function () {
	$('#distribusi_div').show();
	$('#program_penyaluran_div').hide();
  $('#wilayah_div').hide();
  $('#wilayah_div_line').hide();
  $('#jenis_zakat__text_div').show();
	$('#jenis_zakat_div').show();
  $('#jumlah_paket_div').hide();
  $('#table_zakat').show();
  $('#table_infaq').hide();

  $('#program_qurban_div').hide();
  $('#program_qurban_div_text').hide();
  $('#jenis_kurban_div').hide();
  $('#wilayah_qurban_div').hide();
  $('#distribusi_qurban_div').hide();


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
        // var id_qurban = document.getElementById('product_qurban');
        var nominal = document.getElementById("nominal");
        // x1:zakat,x2:infaq,x3:wakaf,x4:qurban
        if (a == "Qurban"){
            $('#distribusi_div').hide();
            $('#program_penyaluran_div').hide();
            $('#program_penyaluran_div_text').hide();
            $('#wilayah_div').hide();
            $('#wilayah_div_line').hide();
            $('#jenis_zakat__text_div').hide();
            $('#jenis_zakat_div').hide();

            $('#distribusi_qurban_div').show();
            $('#wilayah_qurban_div').hide();
            $('#jenis_kurban_div').show();
            $('#program_qurban_div').hide();
            $('#program_qurban_div_text').show();



            // id_qurban.value = "";
            nominal.readOnly = false;
            nominal.value = 0;
        }else{
            var x1 = document.getElementById("akad_nm1").value;
            var x2 = document.getElementById("akad_nm2").value;
            var x3 = document.getElementById("akad_nm3").value;
            var x4 = document.getElementById("akad_nm4").value;

            var y1 = document.getElementById("is_distribusi_man1").value;
            var y2 = document.getElementById("is_distribusi_man2").value;
            var y3 = document.getElementById("is_distribusi_man3").value;
            var y4 = document.getElementById("is_distribusi_man4").value;


            var akd = a
            var m = document.getElementById('metoda_pembayaran').value;
            // console.log('zzzzzzzzzzzzzzzzzzz_metoda_pembayaran',m)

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



            if (a == x1) {
                  $('#distribusi_div').show();
                  $('#program_penyaluran_div').hide();
                  $('#program_penyaluran_div_text').show();
                  $('#wilayah_div').hide();
                  $('#wilayah_div_line').hide();
                  $('#jenis_zakat__text_div').show();
                  $('#jenis_zakat_div').show();

                  $('#wilayah_qurban_div').hide();
                  $('#distribusi_qurban_div').hide();
                  $('#jenis_kurban_div').hide();
                  $('#program_qurban_div').hide();
                  $('#program_qurban_div_text').hide();

                  $('#table_zakat').show();
                  $('#table_infaq').hide();
                  nominal.readOnly = false;
                  nominal.value = 0;
            }else if (a == x2 && y2 == 'True') {
              $('#distribusi_div').show();
              $('#program_penyaluran_div').hide();
              $('#program_penyaluran_div_text').show();
              $('#wilayah_div').hide();
              $('#wilayah_div_line').hide();
              $('#jenis_zakat__text_div').hide();
              $('#jenis_zakat_div').hide();

              $('#distribusi_qurban_div').hide();
              $('#wilayah_qurban_div').hide();
              $('#jenis_kurban_div').hide();
              $('#program_qurban_div').hide();
              $('#program_qurban_div_text').hide();

              $('#table_zakat').hide();
              $('#table_infaq').show();
              nominal.readOnly = false;
              nominal.value = 0;
            }else if (a == x3 && y3 == 'True') {
                  $('#distribusi_div').hide();
                  $('#program_penyaluran_div').hide();
                  $('#program_penyaluran_div_text').show();
                  $('#wilayah_div').hide();
                  $('#wilayah_div_line').hide();
                  $('#jenis_zakat__text_div').hide();
                  $('#jenis_zakat_div').hide();

                  $('#distribusi_qurban_div').hide();
                  $('#wilayah_qurban_div').hide();
                  $('#jenis_kurban_div').hide();
                  $('#program_qurban_div').hide();
                  $('#program_qurban_div_text').hide();

                  $('#table_zakat').hide();
                  $('#table_infaq').show();
                  nominal.readOnly = false;
                  nominal.value = 0;
              }
              else if (a == x4 && y4 == 'True') {
                    $('#distribusi_div').hide();
                    $('#distribusi_qurban_div').show();
                    $('#program_penyaluran_div').hide();
                    $('#program_penyaluran_div_text').hide();
                    $('#wilayah_div').hide();
                    $('#wilayah_qurban_div').hide();
                    $('#wilayah_div_line').hide();
                    $('#jenis_zakat__text_div').hide();
                    $('#jenis_zakat_div').hide();
                    $('#jenis_kurban_div').show();
                    $('#program_qurban_div').hide();
                    $('#program_qurban_div_text').show();
                    id_qurban.value = "";
                    nominal.readOnly = false;
                    nominal.value = 0;
              }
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
            x6.style.display = "block";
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
        var m = this.value;
        var akd = $('#akad_donasi input[type=radio]:checked').val();
        // console.log('xxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxx_akad',akd,m)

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
    
    document.getElementById("wilayah").addEventListener('change', dowilayah);
    function dowilayah(){
        var a = this.value;
        var kab = document.getElementById("kab");
        kab.options.length = 0;

        var request = new XMLHttpRequest()
        request.open('GET', 'kabupaten_api?wilayah_id='+a+'&token=eferewr32432dfdsfdsfs321321', true)
        request.onload = function() {
          var data = JSON.parse(this.response)
          if (request.status >= 200 && request.status < 400) {
            data.forEach(row => {
                var opt = document.createElement('option');
                opt.appendChild( document.createTextNode(row.name) );
                opt.value = row.id; 
                kab.appendChild(opt); 
            })

            var opt = document.createElement('option');
            opt.appendChild( document.createTextNode('') );
            opt.value = '';
            opt.selected = 'selected'; 
            kab.appendChild(opt);

          } else {
            console.log('error')
          }
        }

        request.send()

        var kab2 = kab.value;
        var akad_donasi = $("input[type=radio][name='akad_donasi']:checked").val();
        // console.log('xxxxxxxxxxxxxxxxxxxxxxxxxxxxxx_akad_donasi',akad_donasi)

        var program_penyaluran = document.getElementById("program_penyaluran");
        program_penyaluran.options.length = 0;
        var request1 = new XMLHttpRequest()
        request1.open('GET', 'program_api?wilayah_id='+a+'&kab_id='+kab2+'&akad_donasi_nm='+akad_donasi+'&token=eferewr32432dfdsfdsfs321321', true)
        request1.onload = function() {
          var data = JSON.parse(this.response)
          if (request1.status >= 200 && request1.status < 400) {
            data.forEach(row => {
                var opt = document.createElement('option');
                opt.appendChild( document.createTextNode(row.name) );
                opt.value = row.id; 
                program_penyaluran.appendChild(opt);
            })
           } else {
            console.log('error')
          }
        }

        request1.send()

        // var kab2 = kab.value;
        // var contDiv = document.getElementById("containerDiv");
        // var request1 = new XMLHttpRequest()
        // request1.open('GET', 'program_api?wilayah_id='+a+'&kab_id='+kab2+'&token=eferewr32432dfdsfdsfs321321', true)
        // request1.onload = function() {
        //   var data = JSON.parse(this.response)
        //   if (request1.status >= 200 && request1.status < 400) {
        //     data.forEach(row => {

        //         var radioNo = document.createElement("input");
        //         radioNo.setAttribute("type", "radio");
        //         radioNo.setAttribute("id", row.name);
        //         radioNo.setAttribute("value", row.id);
        //         radioNo.setAttribute("name", "program_penyaluran");

        //         var lblNo = document.createElement("label");
        //         lblNo.innerHTML = "&nbsp;&nbsp;"+row.name;
        //         contDiv.appendChild(radioNo);
        //         contDiv.appendChild(lblNo);
        //         var spaceBr = document.createElement("br");
        //         contDiv.appendChild(spaceBr);

        //     })
        //   } else {
        //     console.log('error')
        //   }
        // }

        // request1.send()

        $('#program_penyaluran_div_text').hide();
        $('#program_penyaluran_div').hide();
        $('#program_penyaluran_div').show();

        $('#program_qurban_div').hide();
        $('#program_qurban_div_text').hide();
    }

    document.getElementById("kab").addEventListener('change', dokab);
    function dokab(){
        var kab = this.value;
        var wilayah_id = document.getElementById("wilayah").value;
        var akad_donasi = $("input[type=radio][name='akad_donasi']:checked").val();
        var program_penyaluran = document.getElementById("program_penyaluran");
        program_penyaluran.options.length = 0;
        
        var request1 = new XMLHttpRequest()
        request1.open('GET', 'program_api?wilayah_id='+wilayah_id+'&kab_id='+kab+'&akad_donasi_nm='+akad_donasi+'&token=eferewr32432dfdsfdsfs321321', true)
        request1.onload = function() {
          var data = JSON.parse(this.response)
          if (request1.status >= 200 && request1.status < 400) {
            data.forEach(row => {
                var opt = document.createElement('option');
                opt.appendChild( document.createTextNode(row.name) );
                opt.value = row.id; 
                program_penyaluran.appendChild(opt);
            })
          } else {
            console.log('error')
          }
        }

        request1.send()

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

    // $('input[type=radio][name=product_qurban]').change(function() {
    //     b = $(this).val()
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
    // });

    document.getElementById("product_qurban").addEventListener('change', doproduct_kurban);
    function doproduct_kurban(){
        var b = this.value;
        var x = document.getElementById("jumlah_kurban");
        var nominal = document.getElementById("nominal");
        var bentukqurban_id = document.getElementById("btk_qurban");
        var bentukqurban_nm = document.getElementById("bentukqurban_nm");
        var d = document.getElementById("jumlah_paket").value;
        
        if (b > 0){
            x.value = 1;

            nominal.readOnly = true;
            q_price = 'q_price'+b
            var q = document.getElementById(q_price).value;
            q_bentukqurban = 'q_bentukqurban'+b
            var bq = document.getElementById(q_bentukqurban).value;
            q_bentukqurban_nm = 'q_bentukqurban_nm'+b
            var bqnm = document.getElementById(q_bentukqurban_nm).value;

            bentukqurban_id.value = bq
            bentukqurban_nm.value = bqnm
            nominal.value = q * 1 +(d*250000); 

        }else{
            x.value = 0;
            nominal.value = 0;
            nominal.readOnly = false;
        }
    }

    document.getElementById("jumlah_kurban").addEventListener('change', dojumlah_kurban);
    function dojumlah_kurban(){
        var c = this.value;
        var d = document.getElementById("jumlah_paket").value;

        var id_qurban = document.getElementById('product_qurban').value;
        // var id_qurban = $("input[type=radio][name='product_qurban']:checked").val();
        qurb = 'q_price'+ id_qurban
        var q = document.getElementById(qurb).value;

        var nominal = document.getElementById("nominal");

        nominal.value = q * c + (d * 250000);
    }


    document.querySelector('#kado_idul_adha').addEventListener('change', changeHandler);
    function changeHandler(){
        var c = document.getElementById("jumlah_kurban").value;
        var d = document.getElementById("jumlah_paket");

        var id_qurban = document.getElementById('product_qurban').value;
        // var id_qurban = $("input[type=radio][name='product_qurban']:checked").val();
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

        var id_qurban = document.getElementById('product_qurban').value;
        // var id_qurban = $("input[type=radio][name='product_qurban']:checked").val();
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

