window.onload = function () {
	document.getElementById("program_penyaluran_div").style.display = "none";
	document.getElementById("wilayah_div").style.display = "none";
	document.getElementById("wilayah_div_line").style.display = "none";
	document.getElementById("jenis_zakat__text_div").style.display = "block";
	document.getElementById("jenis_zakat_div").style.display = "block";
	// document.getElementById("jumlah_paket_div").style.display = "none";
	document.getElementById("table_zakat").style.display = "block";
	document.getElementById("table_infaq").style.display = "none";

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

    document.getElementById("email_wa").addEventListener('change', doEmail_WA);
    function doEmail_WA(){
        var w = this.value;
        var e = document.getElementById("email");
        var t = document.getElementById("telepon");
        e.value = w;
        t.value = w;
    }

    document.getElementById("akad_donasi").addEventListener('change', doAkad);
    function doAkad(){
        var a = $('#akad_donasi input[type=radio]:checked').val();
        var nominal = document.getElementById("nominal");
        // x1:zakat,x2:infaq,x3:wakaf,x4:qurban

            var x1 = document.getElementById("akad_nm1").value;
            var x2 = document.getElementById("akad_nm2").value;
            var x3 = document.getElementById("akad_nm3").value;

            var y1 = document.getElementById("is_distribusi_man1").value;
            var y2 = document.getElementById("is_distribusi_man2").value;
            var y3 = document.getElementById("is_distribusi_man3").value;

            var akd = a
            var m = document.getElementById('metoda_pembayaran').value;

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
            	document.getElementById("distribusi_div").style.display = "block";
            	document.getElementById("program_penyaluran_div").style.display = "none";
            	document.getElementById("program_penyaluran_div_text").style.display = "block";
            	document.getElementById("wilayah_div").style.display = "none";
            	document.getElementById("wilayah_div_line").style.display = "none";
            	document.getElementById("jenis_zakat__text_div").style.display = "block";
            	document.getElementById("jenis_zakat_div").style.display = "block";

            	document.getElementById("table_zakat").style.display = "block";
            	document.getElementById("table_infaq").style.display = "none";

                  nominal.readOnly = false;
                  nominal.value = 0;
            }else if (a == x2 && y2 == 'True') {
            	document.getElementById("distribusi_div").style.display = "block";
            	document.getElementById("program_penyaluran_div").style.display = "none";
            	document.getElementById("program_penyaluran_div_text").style.display = "block";
            	document.getElementById("wilayah_div").style.display = "none";
            	document.getElementById("wilayah_div_line").style.display = "none";
            	document.getElementById("jenis_zakat__text_div").style.display = "none";
            	document.getElementById("jenis_zakat_div").style.display = "none";

            	document.getElementById("table_zakat").style.display = "none";
            	document.getElementById("table_infaq").style.display = "block";

              nominal.readOnly = false;
              nominal.value = 0;
            }else if (a == x3 && y3 == 'True') {
            	document.getElementById("distribusi_div").style.display = "none";
            	document.getElementById("program_penyaluran_div").style.display = "none";
            	document.getElementById("program_penyaluran_div_text").style.display = "block";
            	document.getElementById("wilayah_div").style.display = "none";
            	document.getElementById("wilayah_div_line").style.display = "none";
            	document.getElementById("jenis_zakat__text_div").style.display = "none";
            	document.getElementById("jenis_zakat_div").style.display = "none";

            	document.getElementById("table_zakat").style.display = "none";
            	document.getElementById("table_infaq").style.display = "block";

                  nominal.readOnly = false;
                  nominal.value = 0;
              }
      }
	// }
    
    document.getElementsByName("distribusi")[0].addEventListener('change', doProgramPenyaluran);
    function doProgramPenyaluran(){

        var x = document.getElementById("program_penyaluran_div");
        var x2 = document.getElementById("program_penyaluran_div_text");
        var x3 = document.getElementById("wilayah_div");
        var x6 = document.getElementById("wilayah_div_line");
        var s = this.value;
        var pos = s.lastIndexOf("Manual");

        if (( pos === -1) || (this.value === "")) {
            x.style.display = "none";
            x2.style.display = "block";
            x3.style.display = "none";
            x6.style.display = "none";
        } else {
            x.style.display = "block";
            x2.style.display = "none";
            x3.style.display = "block";
            x6.style.display = "block";
        }
    }


    
    document.getElementsByName("metoda_pembayaran")[0].addEventListener('change', doBankTujuan);
    function doBankTujuan(){
        var m = this.value;
        var akd = $('#akad_donasi input[type=radio]:checked').val();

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


        document.getElementById("program_penyaluran_div_text").style.display = "none";
        document.getElementById("program_penyaluran_div").style.display = "none";
        document.getElementById("program_penyaluran_div").style.display = "block";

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

        document.getElementById("program_penyaluran_div_text").style.display = "none";
        document.getElementById("program_penyaluran_div").style.display = "none";
        document.getElementById("program_penyaluran_div").style.display = "block";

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
    // document.getElementById("nominal4").addEventListener('change', donominal4);
    // function donominal4(){
    //     var n = document.getElementById("nominal");
    //     var d = document.getElementById("nominal4").value;
    //     n.value = d
    // }

    
}

