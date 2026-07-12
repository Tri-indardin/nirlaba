window.onload = function () {
    var n = document.getElementById("numq").value;
    m = parseInt(n) + 100;

    var b = document.getElementById("wilq_num").value;
    d = parseInt(b)

    e = d
    n = d + m;

    while (e < n){
        a_id = 'a[id="'+e+'"]'
        $(a_id).click(function(){
            a = $(this).attr('id');
            wil_e = '#wilayahq_'+a;
            c = d;
            while (c < n ){
                qurban_all_div = '#wilayahq_'+c;
                $(qurban_all_div).hide();
                c = c+1;
            }
           
            $(wil_e).show();
        }); 
        e = e + 1;
    }


    //==========================scroll menu======================================================================================    

    
    var $header = $('div.navbar.navbar-default.navbar-static-top'),
    logo = $('.navbar-brand.logo'),
    is_dark = $header.hasClass('dark'),
    is_transparent = $header.hasClass('transparent'),
    fixedClass = is_transparent ? 'dark-fixed' : 'fixed',
    header_height = $header.outerHeight(),
    headerTopOffset = $header.offset().top,
    headerBottomPos = headerTopOffset + header_height,
    AdminBar = $('#oe_main_menu_navbar'),
    hAdminBar = 0,
    wlogo = logo.width(),
    wlogoimg = logo.find('img').width();

    if($header.length){
    var header_sticky_scroll = function(){
        /*if( $(window).width() < 768 ){
            return;
        }*/
        if( ! $header.hasClass('skin2') ){
            logo.width( wlogo );
        }
        if( $(window).scrollTop() > headerBottomPos){
            var top = hAdminBar;
            if( !$header.hasClass(fixedClass)){
                $header.hide().height('')
                .addClass(fixedClass)
                .css({
                    top : - header_height,
                    display: 'block',
                    backgroundColor: ! is_transparent ? $header.css('backgroundColor') : '',
                    backgroundImage: ! is_transparent ? $header.css('backgroundImage') : ''
                })
                .delay(500)
                .animate({ top: top }, 500, function(){
                    if (is_transparent) $header.removeClass('transparent');
                    if (is_dark) $header.removeClass('dark');
                });
                logo.find('img').css({
                    width : wlogoimg * 0.8,
                    height: 'auto'
                });
            }
        }else if($(window).scrollTop() <= headerTopOffset) {
            logo.find('img').css({ width: wlogoimg });
            $header.stop().removeClass( fixedClass )
                .css({
                    top: 0,
                    height: header_height
                })
                .show();
            setTimeout(function(){$header.height('');}, 400);
        }
    }
    $(window).on('scroll', header_sticky_scroll);
    }

    //================================================================================================================    
    
    
    
    
    
    
}

