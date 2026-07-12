window.onload = function () {
    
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

