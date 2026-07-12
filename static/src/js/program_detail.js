window.onload = function () {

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
    
        //==========================dropdrown menu========================================================================    
    
    //ACCORDION BUTTON ACTION (ON CLICK DO THE FOLLOWING)
    $('.accordionButton').click(function() {

        //REMOVE THE ON CLASS FROM ALL BUTTONS
        $('.accordionButton').removeClass('on');

        if($(this).next().is(':hidden') == false) {
        $(this).next().slideUp('normal');       
        }
          
        //NO MATTER WHAT WE CLOSE ALL OPEN SLIDES
/*      $('.accordionContent').slideUp('normal');*/
   
        //IF THE NEXT SLIDE WASN'T OPEN THEN OPEN IT
        if($(this).next().is(':hidden') == true) {
            
            //ADD THE ON CLASS TO THE BUTTON
            $(this).addClass('on');
              
            //OPEN THE SLIDE
            $(this).next().slideDown('normal');
         } 
          
     });
    
    /*button ke sub*/  
    $('.accordionButton_sub').click(function() {

        //REMOVE THE ON CLASS FROM ALL BUTTONS
        $('.accordionButton_sub').removeClass('on');

        if($(this).next().is(':hidden') == false) {
        $(this).next().slideUp('normal');       
        }
          
        //NO MATTER WHAT WE CLOSE ALL OPEN SLIDES
/*      $('.accordionContent').slideUp('normal');*/
   
        //IF THE NEXT SLIDE WASN'T OPEN THEN OPEN IT
        if($(this).next().is(':hidden') == true) {
            
            //ADD THE ON CLASS TO THE BUTTON
            //$(this).addClass('on');
              
            //OPEN THE SLIDE
            $(this).next().slideDown('normal');
         } 
          
     });



/*** REMOVE IF MOUSEOVER IS NOT REQUIRED ***/
    
    //ADDS THE .OVER CLASS FROM THE STYLESHEET ON MOUSEOVER 
    $('.accordionButton').mouseover(function() {
        $(this).addClass('over');
        
    //ON MOUSEOUT REMOVE THE OVER CLASS
    }).mouseout(function() {
        $(this).removeClass('over');                                        
    });
    
    $('.accordionButton_sub').mouseover(function() {
        $(this).addClass('over');
        
    //ON MOUSEOUT REMOVE THE OVER CLASS
    }).mouseout(function() {
        $(this).removeClass('over');                                        
    });

/*** END REMOVE IF MOUSEOVER IS NOT REQUIRED ***/
    
    
    /********************************************************************************************************************
    CLOSES ALL S ON PAGE LOAD
    ********************************************************************************************************************/   
    $('.accordionContent').hide();
    $('.accordionContent_sub').hide();
    

    //================================================================================================================  
    
    
    
    
    
}

