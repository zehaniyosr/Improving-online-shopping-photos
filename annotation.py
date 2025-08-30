import json

# Example list of image filenames and their captions
annotations = [
#---------------------stagiaires
    {
        "image": "dataset/stagiaire data/01.jpeg",
        "text": "front profile of the person, clean and blank backgroud, the shirt's color is different from the back, pants' color is different from the back, arms away from the body, legs slightly apart, full body picture, fitted shirt, fitted pants, hair up, one person, no mirror reflection"
    },
   {
        "image": "dataset/stagiaire data/02.jpeg",
        "text": "side profile of the person, clean and blank backgroud, the shirt's color is different from the back, pants' color is different from the back, arms away from the body, closed legs, full body picture, fitted shirt, fitted pants, hair up, one person, no mirror reflection"
    },
   {
        "image": "dataset/stagiaire data/03.jpeg",
        "text": "side profile of the person, background contains objects, the shirt's color is different from the back, pants have the same color as the back, arms close to body, closed legs, not full body picture, fitted shirt, fitted pants, hair up, one person, no mirror reflection"
    },
    {
        "image": "dataset/stagiaire data/04.jpeg",
        "text": "front profile of the person, background contains objects, the shirt's color is different from the back, pants have the same color as the back, arms away from the body, legs slightly apart, not full body picture, fitted shirt, fitted pants, hair up, one person, no mirror reflection"
    },
    {
        "image": "dataset/stagiaire data/05.jpeg",
        "text": "side profile of the person, background contains objects, the shirt's color is different from the back, pants have the same color as the back, arms close to body, closed legs, not full body picture, fitted shirt, fitted pants, hair up, one person, no mirror reflection"
    },
    {
        "image": "dataset/stagiaire data/06.jpeg",
        "text": "front profile of the person, background contains objects, the shirt's color is different from the back, pants have the same color as the back, arms away from the body, legs slightly apart, full body picture, fitted shirt, fitted pants, hair up, one person, mirror reflection"
    },
    {
        "image": "dataset/stagiaire data/07.jpeg",
        "text": "front profile of the person, background contains objects, the shirt's color is different from the back, pants' color is different from the back, arms away from the body, legs slightly apart, full body picture, fitted shirt, fitted pants, hair up, one person, mirror reflection"
    },
    {
        "image": "dataset/stagiaire data/08.jpeg",
        "text": "front profile of the person, background contains objects, the shirt's color is different from the back, pants' color is different from the back, arms away from the body, legs slightly apart, full body picture, fitted shirt, fitted pants, hair up, one person, mirror reflection"
    },
    {
        "image": "dataset/stagiaire data/09.jpeg",
        "text": "side profile of the person, background contains objects, the shirt's color is different from the back, pants have the same color as the back, arms close to body, closed legs, not full body picture, fitted shirt, fitted pants, hair up, one person, no mirror reflection"
    },
    {
        "image": "dataset/stagiaire data/10.jpeg",
        "text": "side profile of the person, background contains objects, the shirt's color is different from the back, pants have the same color as the back, arms close to body, closed legs, not full body picture, fitted shirt, fitted pants, hair up, one person, mirror reflection"
    },
    {
        "image": "dataset/stagiaire data/11.jpeg",
        "text": "front profile of the person, background contains objects, the shirt's color is different from the back, pants have the same color as the back, arms away from the body, legs slightly apart, full body picture, fitted shirt, fitted pants, hair up, one person, mirror reflection"
    },
    {
        "image": "dataset/stagiaire data/12.jpeg",
        "text": "side profile of the person, background contains objects, the shirt's color is different from the back, pants have the same color as the back, arms close to body, closed legs, not full body picture, fitted shirt, fitted pants, hair up, one person, mirror reflection"
    },
    {
        "image": "dataset/stagiaire data/13.jpeg",
        "text": "front profile of the person, background contains objects, the shirt's color is different from the back, pants' color is different from the back, arms away from the body, legs slightly apart, full body picture, fitted shirt, fitted pants, hair up, one person, no mirror reflection"
    },
    {
        "image": "dataset/stagiaire data/14.jpeg",
        "text": "front profile of the person, background contains objects, the shirt's color is different from the back, pants have the same color as the back, arms away from the body, legs slightly apart, full body picture, fitted shirt, fitted pants, hair up, one person, mirror reflection"
    },
    {
        "image": "dataset/stagiaire data/15.jpeg",
        "text": "front profile of the person, background contains objects, the shirt's color is different from the back, pants' color is different from the back, arms away from the body, legs slightly apart, full body picture, oversized shirt, fitted pants, hair up, one person, no mirror reflection"
    },
    {
        "image": "dataset/stagiaire data/16.jpeg",
        "text": "side profile of the person, background contains objects, the shirt's color is different from the back, pants' color is different from the back, arms close to body, closed legs, full body picture, oversized shirt, fitted pants, hair up, one person, no mirror reflection"
    },
    {
        "image": "dataset/stagiaire data/17.jpeg",
        "text": "front profile of the person, background contains objects, the shirt's color is different from the back, pants' color is different from the back, arms away from the body, legs slightly apart, full body picture, oversized shirt, fitted pants, hair up, one person, no mirror reflection"
    },
    {
        "image": "dataset/stagiaire data/18.jpeg",
        "text": "side profile of the person, background contains objects, the shirt's color is different from the back, pants' color is different from the back, arms close to body, closed legs, full body picture, fitted shirt, fitted pants, hair up, one person, no mirror reflection"
    },
    {
        "image": "dataset/stagiaire data/19.jpeg",
        "text": "front profile of the person, background contains objects, the shirt's color is different from the back, pants' color is different from the back, arms away from the body, legs slightly apart, full body picture, oversized shirt, fitted pants, hair up, one person, no mirror reflection"
    },
    {
        "image": "dataset/stagiaire data/20.jpeg",
        "text": "side profile of the person, background contains objects, the shirt's color is different from the back, pants' color is different from the back, arms close to body, closed legs, full body picture, oversized shirt, fitted pants, hair up, one person, no mirror reflection"
    },
    {
        "image": "dataset/stagiaire data/21.jpeg",
        "text": "side profile of the person, background contains objects, the shirt's color is different from the back, pants' color is different from the back, arms close to body, closed legs, full body picture, oversized shirt, fitted pants, hair up, one person, no mirror reflection"
    },
    {
        "image": "dataset/stagiaire data/22.jpeg",
        "text": "front profile of the person, clean and blank background,  the shirt's color is different from the back, pants' color is different from the back, arms away from the body, legs slightly apart, full body picture, fitted shirt, oversized pants, hair down, one person, no mirror reflection"
    },
    {
        "image": "dataset/stagiaire data/23.jpeg",
        "text": "side profile of the person, clean and blank background,  the shirt's color is different from the back, pants' color is different from the back, arms close to body, closed legs, full body picture, fitted shirt, oversized pants, hair down, one person, no mirror reflection"
    },
    {
        "image": "dataset/stagiaire data/24.jpeg",
        "text": "side profile of the person, background contains objects,  the shirt's color is different from the back, pants' color is different from the back, arms close to body, closed legs, full body picture, fitted shirt, fitteded pants, hair up, one person, no mirror reflection"
    },
    {
        "image": "dataset/stagiaire data/25.jpeg",
        "text": "front profile of the person, background contains objects,  the shirt's color is different from the back, pants' color is different from the back, arms away from the body, legs slightly apart, full body picture, oversized shirt, fitted pants, hair up, one person, no mirror reflection"
    },
    {
        "image": "dataset/stagiaire data/26.jpeg",
        "text": "front profile of the person, background contains objects,  the shirt's color is different from the back, pants' color is different from the back, arms away from the body, legs slightly apart, full body picture, oversized shirt, fitted pants, hair up, one person, no mirror reflection"
    },
    {
        "image": "dataset/stagiaire data/27.jpeg",
        "text": "side profile of the person, background contains objects,  the shirt's color is different from the back, pants' color is different from the back, arms away from the body, closed legs, full body picture, fitted shirt, fitted pants, hair up, one person, no mirror reflection"
    },
#-----------------------------welyne
    {
        "image": "dataset/welyne data/fizz.jpg",
        "text": "front profile of the person, background contains objects, the shirt's color is different from the back, pants' color is different from the back, arms away from the body, legs slightly apart, full body picture, fitted shirt, oversized pants, hair up, one person, no mirror reflection"
    },
    {
        "image": "dataset/welyne data/front_m.jpeg",
        "text": "front profile of the person, clean and blank background, the shirt's color is different from the back, pants' color is different from the back, arms away from the body, legs slightly apart, full body picture, fitted shirt, fitted pants, hair up, one person, no mirror reflection"
    },
    {
        "image": "dataset/welyne data/front_w.jpeg",
        "text": "front profile of the person, clean and blank background, the shirt's color is different from the back, pants' color is different from the back, arms away from the body, legs slightly apart, full body picture, fitted shirt, fitted pants, hair up, one person, no mirror reflection"
    },
    {
        "image": "dataset/welyne data/side_m.jpeg",
        "text": "side profile of the person, clean and blank background, the shirt's color is different from the back, pants' color is different from the back, arms close to body, closed legs, full body picture, fitted shirt, fitted pants, hair up, one person, no mirror reflection"
    },
    {
        "image": "dataset/welyne data/side_w.jpeg",
        "text": "side profile of the person, clean and blank background, the shirt's color is different from the back, pants' color is different from the back, arms close to body, closed legs, full body picture, fitted shirt, fitted pants, hair up, one person, no mirror reflection"
    },
    {
        "image": "dataset/welyne data/front.jpeg",
        "text": "front profile of the person, background contains objects, the shirt's color is different from the back, pants have the same color as the back, arms away from the body, legs slightly apart, full body picture, fitted shirt, oversized pants, hair up, one person, no mirror reflection"
    },
    {
        "image": "dataset/welyne data/side.jpeg",
        "text": "side profile of the person, background contains objects, the shirt's color is different from the back, pants' color is different from the back, arms close to body, closed legs, not full body picture, fitted shirt, oversized pants, hair up, one person, no mirror reflection"
    },
    {
        "image": "dataset/welyne data/pixie_f.png",
        "text": "front profile of the person, clean and blank background, the shirt's color is different from the back, pants' color is different from the back, arms away from body, legs slightly apart, full body picture, fitted shirt, fitted pants, hair up, one person, no mirror reflection"
    },
    {
        "image": "dataset/welyne data/pixie_s.png",
        "text": "side profile of the person, clean and blank background, the shirt's color is different from the back, pants' color is different from the back, arms close to body, closed legs, full body picture, fitted shirt, fitted pants, hair up, one person, no mirror reflection"
    },
#-----------------------shutterstock
    {
        "image": "dataset/shutterstock/beautiful-woman-wearing-minimalist-shirt_23-2149317817.jpg",
        "text": "front profile of the person, background contains objects, the shirt's color is different from the back, pants' color is different from the back, arms close to body, closed legs, full body picture, fitted shirt, fitted pants, hair up, one person, no mirror reflection"
    },
    {
        "image": "dataset/shutterstock/business-woman-fast-walking_1163-3496.jpg",
        "text": "side profile of the person, background contains objects, the shirt's color is different from the back, pants' color is different from the back, arms close to body, legs slightly apart, not full body picture, oversized shirt, fitted pants, hair up, one person, no mirror reflection"
    },
    {
        "image": "dataset/shutterstock/cheerful-worker-with-sky-background_1149-158.png",
        "text": "front profile of the person, clean and blank background, the shirt's color is different from the back, pants' color is different from the back, arms close to body, legs slightly apart, full body picture, oversized shirt, fitted pants, hair up, one person, no mirror reflection"
    },   
    {
        "image": "dataset/shutterstock/elegant-man-drinking-street.jpg",
        "text": "side profile of the person, background contains objects, the shirt's color is different from the back, pants have the same color as the back, arms away from the body, legs slightly apart, full body picture, fitted shirt, fitted pants, hair up, one person, no mirror reflection"
    },   
    {
        "image": "dataset/shutterstock/full-shot-man-carrying-bag_23-2149963920.jpg",
        "text": "front profile of the person, background contains objects, the shirt's color is different from the back, pants' color is different from the back, arms close to body, legs slightly apart, full body picture, oversized shirt, fitted pants, hair up, more than one person, no mirror reflection"
    },  
    {
        "image": "dataset/shutterstock/full-shot-man-drinking-coffee.jpg",
        "text": "side profile of the person, clean and blank background, the shirt's color is different from the back, pants' color is different from the back, arms away from the body, legs slightly apart, full body picture, oversized shirt, fitted pants, hair up, one person, no mirror reflection"
    }, 
    {
        "image": "dataset/shutterstock/full-shot-modern-woman-walking_23-2148993877.jpg",
        "text": "side profile of the person, background contains objects, shirt has the same color as the back, pants have the same color as the back, arms away from the body, legs slightly apart, full body picture, oversized shirt, fitted pants, hair up, one person, no mirror reflection"
    }, 
    {
        "image": "dataset/shutterstock/handsome-man-talking-phone.jpg",
        "text": "front profile of the person, background contains objects,  shirt has the same color as the back, pants have the same color as the back, arms close to body, legs slightly apart, full body picture, oversized shirt, fitted pants, hair up, one person, no mirror reflection"
    },
    {

        "image": "dataset/shutterstock/Screenshot 2024-07-03 120926.png",
        "text": "front profile of the person, background contains objects,  the shirt's color is different from the back, pants' color is different from the back, arms close to body, legs slightly apart, full body picture, fitted shirt, fitted pants, hair up, other people behind the person, no mirror reflection"
     },
    {
        "image": "dataset/shutterstock/Studio photoshoot pose reference _Insta_ savina_kalinova_k.jpg",
        "text": "front profile of the person, clean and blank background,  the shirt's color is different from the back, pants' color is different from the back, arms close to body, legs slightly apart, full body picture, fitted shirt, fitted pants, hair up, one person, no mirror reflection"
    },
    {
        "image": "dataset/shutterstock/Screenshot 2024-07-03 120640.png",
        "text": "front profile of the person, background contains objects,  the shirt's color is different from the back, pants' color is different from the back, arms close to body, legs slightly apart, full body picture, oversized shirt, oversized pants, hair up, other people behind the person, no mirror reflection"
  },
    {
        "image": "dataset/shutterstock/urban-portrait-young-woman-with-long-pink-hair_23-2149122866.jpg",
        "text": "front profile of the person, background contains objects,  the shirt's color is different from the back, pants' color is different from the back, arms close to body, legs slightly apart, full body picture, fitted shirt, oversized pants, hair down, more than one person, no mirror reflection"
    },
#----------------------------white background
    {
        "image": "dataset/white_bg/1.jpeg",
        "text": "side profile of the person, clean and blank background,  the shirt's color is different from the back, pants' color is different from the back, arms away from the body, closed legs, full body picture, fitted shirt, fitted pants, hair down, one person, no mirror reflection"
    },
    {
        "image": "dataset/white_bg/2.jpeg",
        "text": "front profile of the person, clean and blank background,  the shirt's color is different from the back, pants' color is different from the back, arms close to body, closed legs, full body picture, fitted shirt, fitted pants, hair down, one person, no mirror reflection"
    },
    {
        "image": "dataset/white_bg/3.jpeg",
        "text": "front profile of the person, clean and blank background,  the shirt's color is different from the back, pants' color is different from the back, arms close to body, closed legs, full body picture, fitted shirt, fitted pants, hair down, one person, no mirror reflection"
    },
    {
        "image": "dataset/white_bg/4.jpeg",
        "text": "front profile of the person, clean and blank background,  the shirt's color is different from the back, pants' color is different from the back, arms close to body, closed legs, full body picture, fitted shirt, fitted pants, hair up, one person, no mirror reflection"
    },
    {
        "image": "dataset/white_bg/5.jpeg",
        "text": "side profile of the person, clean and blank background,  the shirt's color is different from the back, pants' color is different from the back, arms close to body, closed legs, full body picture, fitted shirt, fitted pants, hair down, one person, no mirror reflection"
    },
    {
        "image": "dataset/white_bg/6.jpeg",
        "text": "side profile of the person, clean and blank background,  the shirt's color is different from the back, pants' color is different from the back, arms close to body, closed legs, full body picture, fitted shirt, oversized pants, hair down, one person, no mirror reflection"
    },
    {
        "image": "dataset/white_bg/7.jpeg",
        "text": "front profile of the person, clean and blank background,  the shirt's color is different from the back, pants' color is different from the back, arms close to body, closed legs, full body picture, fitted shirt, fitted pants, hair down, one person, no mirror reflection"
    },
    {
        "image": "dataset/white_bg/8.jpeg",
        "text": "front profile of the person, clean and blank background,  the shirt's color is different from the back, pants' color is different from the back, arms close to body, legs slightly apart, not full body picture, fitted shirt, fitted pants, hair up, one person, no mirror reflection"
    },
        {
        "image": "dataset/white_bg/9.jpeg",
        "text": "side profile of the person, clean and blank background,  the shirt's color is different from the back, pants' color is different from the back, arms close to body, legs slightly apart, full body picture, fitted shirt, fitted pants, hair up, one person, no mirror reflection"
    },
        {
        "image": "dataset/white_bg/10.jpeg",
        "text": "side profile of the person, clean and blank background,  the shirt's color is different from the back, pants' color is different from the back, arms close to body, closed legs, full body picture, oversized shirt, fitted pants, hair down, one person, no mirror reflection"
    },
    {
        "image": "dataset/white_bg/11.jpeg",
        "text": "front profile of the person, clean and blank background,  the shirt's color is different from the back, pants' color is different from the back, arms close to body, closed legs, full body picture, oversized shirt, oversized pants, hair down, one person, no mirror reflection"
    },
    {
        "image": "dataset/white_bg/12.jpeg",
        "text": "side profile of the person, clean and blank background,  the shirt's color is different from the back, pants' color is different from the back, arms close to body, closed legs, full body picture, fitted shirt, fitted pants, hair down, one person, no mirror reflection"
    },
    {
        "image": "dataset/white_bg/13.jpeg",
        "text": "front profile of the person, clean and blank background,  the shirt's color is different from the back, pants' color is different from the back, arms close to body, legs slightly apart, full body picture, fitted shirt, fitted pants, hair down, one person, no mirror reflection"
    },
    {
        "image": "dataset/white_bg/14.jpeg",
        "text": "side profile of the person, clean and blank background,  the shirt's color is different from the back, pants' color is different from the back, arms close to body, closed legs, full body picture, oversized shirt, fitted pants, hair down, one person, no mirror reflection"
    },
    {
        "image": "dataset/white_bg/15.jpeg",
        "text": "front profile of the person, clean and blank background,  the shirt's color is different from the back, pants' color is different from the back, arms close to body, closed legs, full body picture, fitted shirt, oversized pants, hair down, one person, no mirror reflection"
    },
#----------------------------didacticiel
    {
        "image": "dataset/welyne data/green_f.png",
        "text": "front profile of the person, clean and blank background,  the shirt's color is different from the back, pants' color is different from the back, arms away from the body, legs slightly apart, full body picture, fitted shirt, fitted pants, hair up, one person, no mirror reflection"
    },
    {
        "image": "dataset/welyne data/bob_f_bg.png",
        "text": "front profile of the person, background contains objects,  the shirt's color is different from the back, pants have the same color as the back, arms away from the body, legs slightly apart, full body picture, fitted shirt, fitted pants, hair up, one person, no mirror reflection"
    },
    {
        "image": "dataset/welyne data/bob_f.png",
        "text": "front profile of the person, clean and blank background,  the shirt's color is different from the back, pants' color is different from the back, arms away from the body, legs slightly apart, full body picture, fitted shirt, fitted pants, hair up, one person, no mirror reflection"
    },
    {
        "image": "dataset/welyne data/bob_s.png",
        "text": "side profile of the person, clean and blank background,  the shirt's color is different from the back, pants' color is different from the back, arms close to body, closed legs, full body picture, fitted shirt, fitted pants, hair up, one person, no mirror reflection"
    },
     {
        "image": "dataset/welyne data/mobiletailor_s.png",
        "text": "side profile of the person, clean and blank background,  the shirt's color is different from the back, pants' color is different from the back, arms close to body, closed legs, full body picture, fitted shirt, fitted pants, hair up, one person, no mirror reflection"
    },   
    {
        "image": "dataset/welyne data/mobiletailor_f.png",
        "text": "front profile of the person, clean and blank background,  the shirt's color is different from the back, pants' color is different from the back, arms away from the body, legs slightly apart, full body picture, fitted shirt, fitted pants, hair up, one person, no mirror reflection"
    },
     {
        "image": "dataset/welyne data/avatar_s.png",
        "text": "side profile of the person, clean and blank background,  the shirt's color is different from the back, pants' color is different from the back, arms close to body, closed legs, full body picture, fitted shirt, fitted pants, hair up, one person, no mirror reflection"
    }, 
#-----------------------------tooiin
     {
        "image": "dataset/tooiin/IMG_0676_HEIC.jpg",
        "text": "front profile of the person, background contains objects,  the shirt's color is different from the back, pants' color is different from the back, arms away from the body, legs slightly apart, full body picture, fitted shirt, fitted pants, hair up, one person, no mirror reflection"
    }, 
     {
        "image": "dataset/tooiin/IMG_0678_HEIC.jpg",
        "text": "side profile of the person, background contains objects,  the shirt's color is different from the back, pants' color is different from the back, arms close to body, closed legs, full body picture, fitted shirt, fitted pants, hair up, more than one person, no mirror reflection"
    }, 
     {
        "image": "dataset/tooiin/IMG_0682_HEIC.jpg",
        "text": "front profile of the person, background contains objects,  the shirt's color is different from the back, pants' color is different from the back, arms away from the body, legs slightly apart, full body picture, fitted shirt, fitted pants, hair up, one person, no mirror reflection"
    }, 
    {
        "image": "dataset/tooiin/IMG_0685_HEIC.jpg",
        "text": "side profile of the person, clean and blank background, the shirt's color is different from the back, pants' color is different from the back, arms close to body, closed legs, full body picture, fitted shirt, fitted pants, hair up, one person, no mirror reflection"
    }, 
     {
        "image": "dataset/tooiin/IMG_0689_HEIC.jpg",
        "text": "front profile of the person, clean and blank background,  the shirt's color is different from the back, pants' color is different from the back, arms away from the body, legs slightly apart, full body picture, fitted shirt, fitted pants, hair up, one person, no mirror reflection"
    },     
    {
        "image": "dataset/tooiin/IMG_0692_HEIC.jpg",
        "text": "side profile of the person, clean and blank background, the shirt's color is different from the back, pants' color is different from the back, arms close to body, closed legs, full body picture, fitted shirt, fitted pants, hair up, one person, no mirror reflection"
    }, 
     {
        "image": "dataset/tooiin/IMG_0695_HEIC.jpg",
        "text": "front profile of the person, clean and blank background,  the shirt's color is different from the back, pants' color is different from the back, arms away from the body, legs slightly apart, full body picture, fitted shirt, fitted pants, hair up, one person, no mirror reflection"
    },  
     {
        "image": "dataset/tooiin/IMG_0698_HEIC.jpg",
        "text": "side profile of the person, clean and blank background,  the shirt's color is different from the back, pants' color is different from the back, arms close to body, closed legs, full body picture, fitted shirt, fitted pants, hair up, one person, no mirror reflection"
    },
    {
        "image": "dataset/tooiin/IMG_0701_HEIC.jpg",
        "text": "front profile of the person, clean and blank background,  the shirt's color is different from the back, pants' color is different from the back, arms away from the body, legs slightly apart, full body picture, fitted shirt, fitted pants, hair up, one person, no mirror reflection"
    }, 
     {
        "image": "dataset/tooiin/IMG_0704_HEIC.jpg",
        "text": "side profile of the person, clean and blank background,  the shirt's color is different from the back, pants' color is different from the back, arms close to body, closed legs, full body picture, fitted shirt, fitted pants, hair up, one person, no mirror reflection"
    },
     {
        "image": "dataset/tooiin/IMG_0708_HEIC.jpg",
        "text": "front profile of the person, background contains objects,  the shirt's color is different from the back, pants' color is different from the back, arms away from the body, legs slightly apart, full body picture, fitted shirt, fitted pants, hair up, one person, no mirror reflection"
    },    
     {
        "image": "dataset/tooiin/IMG_0710_HEIC.jpg",
        "text": "side profile of the person, background contains objects, the shirt's color is different from the back, pants' color is different from the back, arms close to body, closed legs, full body picture, fitted shirt, fitted pants, hair up, one person, no mirror reflection"
    },
     {
        "image": "dataset/tooiin/IMG_0711_HEIC.jpg",
        "text": "side profile of the person, background contains objects, the shirt's color is different from the back, pants' color is different from the back, arms close to body, closed legs, full body picture, fitted shirt, fitted pants, hair up, one person, no mirror reflection"
    },
     {
        "image": "dataset/tooiin/IMG_0714_HEIC.jpg",
        "text": "front profile of the person, clean and blank background,  the shirt's color is different from the back, pants' color is different from the back, arms away from the body, legs slightly apart, full body picture, fitted shirt, fitted pants, hair up, one person, no mirror reflection"
    },
     {
        "image": "dataset/tooiin/IMG_0717_HEIC.jpg",
        "text": "side profile of the person, clean and blank background, the shirt's color is different from the back, pants' color is different from the back, arms close to body, closed legs, full body picture, fitted shirt, fitted pants, hair up, one person, no mirror reflection"
    }, 
    {
        "image": "dataset/tooiin/IMG_0721_HEIC.jpg",
        "text": "front profile of the person, background contains objects, the shirt's color is different from the back, pants' color is different from the back, arms away from the body, legs slightly apart, full body picture, fitted shirt, fitted pants, hair up, one person, no mirror reflection"
    },   
     {
        "image": "dataset/tooiin/IMG_0723_HEIC.jpg",
        "text": "side profile of the person, background contains objects, the shirt's color is different from the back, pants' color is different from the back, arms close to body, closed legs, full body picture, fitted shirt, fitted pants, hair up, one person, no mirror reflection"
    },
     {
        "image": "dataset/tooiin/IMG_0728_HEIC.jpg",
        "text": "front profile of the person, background contains objects, the shirt's color is different from the back, pants' color is different from the back, arms away from the body, legs slightly apart, full body picture, fitted shirt, fitted pants, hair up, one person, no mirror reflection"
    }, 
    {
        "image": "dataset/tooiin/IMG_0731_HEIC.jpg",
        "text": "side profile of the person, background contains objects, the shirt's color is different from the back, pants' color is different from the back, arms close to body, closed legs, full body picture, fitted shirt, fitted pants, hair up, one person, no mirror reflection"
    }, 
     {
        "image": "dataset/tooiin/IMG_0737_HEIC.jpg",
        "text": "front profile of the person, background contains objects, the shirt's color is different from the back, pants' color is different from the back, arms away from the body, legs slightly apart, full body picture, fitted shirt, fitted pants, hair up, one person, mirror reflection"
    },  
      {
        "image": "dataset/tooiin/IMG_0739_HEIC.jpg",
        "text": "side profile of the person, background contains objects, the shirt's color is different from the back, pants' color is different from the back, arms close to body, closed legs, full body picture, fitted shirt, fitted pants, hair up, one person, mirror reflection"
    },   
    {
        "image": "dataset/tooiin/IMG_0740_HEIC.jpg",
        "text": "side profile of the person, background contains objects, the shirt's color is different from the back, pants' color is different from the back, arms close to body, closed legs, full body picture, fitted shirt, fitted pants, hair up, one person, mirror reflection"
    }, 
     {
        "image": "dataset/tooiin/IMG_0749_HEIC.jpg",
        "text": "front profile of the person, background contains objects, the shirt's color is different from the back, pants' color is different from the back, arms away from the body, legs slightly apart, full body picture, fitted shirt, fitted pants, hair up, one person, no mirror reflection"
    },  
    {
        "image": "dataset/tooiin/IMG_0753_HEIC.jpg",
        "text": "side profile of the person, background contains objects, the shirt's color is different from the back, pants' color is different from the back, arms close to body, closed legs, full body picture, fitted shirt, fitted pants, hair up, more than one person, no mirror reflection"
    },   
    {
        "image": "dataset/tooiin/IMG_0754_HEIC.jpg",
        "text": "side profile of the person, background contains objects, shirt has the same color as the back, pants' color is different from the back, arms close to body, closed legs, full body picture, fitted shirt, fitted pants, hair up, more than one person, no mirror reflection"
    }, 
     {
        "image": "dataset/tooiin/IMG_0761_HEIC.jpg",
        "text": "front profile of the person, clean and blank background,  the shirt's color is different from the back, pants' color is different from the back, arms away from the body, legs slightly apart, full body picture, fitted shirt, fitted pants, hair up, one person, no mirror reflection"
    }, 
     {
        "image": "dataset/tooiin/IMG_0763_HEIC.jpg",
        "text": "side profile of the person, clean and blank background, the shirt's color is different from the back, pants' color is different from the back, arms close to body, closed legs, full body picture, fitted shirt, fitted pants, hair up, one person, no mirror reflection"
    },   
     {
        "image": "dataset/tooiin/IMG_0764_HEIC.jpg",
        "text": "side profile of the person, clean and blank background, the shirt's color is different from the back, pants' color is different from the back, arms close to body, closed legs, full body picture, fitted shirt, fitted pants, hair up, one person, no mirror reflection"
    }, 
    {
        "image": "dataset/tooiin/IMG_0768_HEIC.jpg",
        "text": "front profile of the person, clean and blank background, the shirt's color is different from the back, pants' color is different from the back, arms away from the body, legs slightly apart, full body picture, fitted shirt, oversized pants, hair up, one person, no mirror reflection"
    },  
     {
        "image": "dataset/tooiin/IMG_0770_HEIC.jpg",
        "text": "side profile of the person, clean and blank background, the shirt's color is different from the back, pants' color is different from the back, arms close to body, closed legs, full body picture, fitted shirt, fitted pants, hair up, one person, no mirror reflection"
    }, 
     {
        "image": "dataset/tooiin/IMG_0771_HEIC.jpg",
        "text": "side profile of the person, clean and blank background, the shirt's color is different from the back, pants' color is different from the back, arms close to body, closed legs, full body picture, fitted shirt, fitted pants, hair up, one person, no mirror reflection"
    },   
    {
        "image": "dataset/tooiin/IMG_0774_HEIC.jpg",
        "text": "front profile of the person, background contains objects, the shirt's color is different from the back, pants' color is different from the back, arms away from the body, legs slightly apart, full body picture, fitted shirt, oversized pants, hair up, one person, no mirror reflection"
    },  
    {
        "image": "dataset/tooiin/IMG_0777_HEIC.jpg",
        "text": "side profile of the person, background contains objects, the shirt's color is different from the back, pants' color is different from the back, arms close to body, closed legs, full body picture, fitted shirt, fitted pants, hair up, more than one person, no mirror reflection"
    }, 
    {
        "image": "dataset/tooiin/IMG_0778_HEIC.jpg",
        "text": "side profile of the person, background contains objects, the shirt's color is different from the back, pants' color is different from the back, arms close to body, closed legs, full body picture, fitted shirt, fitted pants, hair up, one person, no mirror reflection"
    }, 
    {
        "image": "dataset/tooiin/IMG_0780_HEIC.jpg",
        "text": "side profile of the person, background contains objects, the shirt's color is different from the back, pants' color is different from the back, arms close to body, closed legs, full body picture, fitted shirt, fitted pants, hair up, one person, no mirror reflection"
    }, 
    {
        "image": "dataset/tooiin/IMG_0783_HEIC.jpg",
        "text": "front profile of the person, background contains objects, the shirt's color is different from the back, pants' color is different from the back, arms away from the body, legs slightly apart, full body picture, fitted shirt, oversized pants, hair up, one person, no mirror reflection"
    },
    {
        "image": "dataset/tooiin/IMG_0785_HEIC.jpg",
        "text": "side profile of the person, background contains objects, the shirt's color is different from the back, pants' color is different from the back, arms close to body, closed legs, full body picture, fitted shirt, fitted pants, hair up, one person, no mirror reflection"
    }, 
    {
        "image": "dataset/tooiin/IMG_0786_HEIC.jpg",
        "text": "side profile of the person, background contains objects, the shirt's color is different from the back, pants' color is different from the back, arms close to body, closed legs, full body picture, fitted shirt, fitted pants, hair up, one person, no mirror reflection"
    }, 
    {
        "image": "dataset/tooiin/IMG_0789_HEIC.jpg",
        "text": "front profile of the person, background contains objects, shirt has the same color as the back, pants' color is different from the back, arms away from the body, legs slightly apart, full body picture, fitted shirt, oversized pants, hair up, more than one person, no mirror reflection"
    },
    {
        "image": "dataset/tooiin/IMG_0791_HEIC.jpg",
        "text": "side profile of the person, background contains objects, shirt has the same color as the back, pants' color is different from the back, arms close to body, closed legs, full body picture, fitted shirt, fitted pants, hair up, more than one person, no mirror reflection"
    },
    {
        "image": "dataset/tooiin/IMG_0795_HEIC.jpg",
        "text": "front profile of the person, background contains objects, the shirt's color is different from the back, pants' color is different from the back, arms away from the body, legs slightly apart, full body picture, fitted shirt, oversized pants, hair up, one person, no mirror reflection"
    },
    {
        "image": "dataset/tooiin/IMG_0798_HEIC.jpg",
        "text": "side profile of the person, background contains objects, the shirt's color is different from the back, pants' color is different from the back, arms close to body, closed legs, full body picture, fitted shirt, fitted pants, hair up, one person, no mirror reflection"
    }, 
    {
        "image": "dataset/tooiin/IMG_0799_HEIC.jpg",
        "text": "side profile of the person, background contains objects, the shirt's color is different from the back, pants' color is different from the back, arms close to body, closed legs, full body picture, fitted shirt, fitted pants, hair up, one person, no mirror reflection"
    }, 
    {
        "image": "dataset/tooiin/IMG_0803_HEIC.jpg",
        "text": "front profile of the person, background contains objects, the shirt's color is different from the back, pants have the same color as the back, arms away from the body, legs slightly apart, full body picture, fitted shirt, oversized pants, hair up, one person, no mirror reflection"
    },
    {
        "image": "dataset/tooiin/IMG_0805_HEIC.jpg",
        "text": "side profile of the person, background contains objects, the shirt's color is different from the back, pants' color is different from the back, arms close to body, closed legs, full body picture, fitted shirt, fitted pants, hair up, one person, no mirror reflection"
    }, 
    {
        "image": "dataset/tooiin/IMG_0806_HEIC.jpg",
        "text": "side profile of the person, background contains objects, the shirt's color is different from the back, pants' color is different from the back, arms close to body, closed legs, full body picture, fitted shirt, fitted pants, hair up, one person, no mirror reflection"
    }, 
    {
        "image": "dataset/tooiin/IMG_0809_HEIC.jpg",
        "text": "front profile of the person, background contains objects, shirt has the same color as the back, pants have the same color as the back, arms away from the body, legs slightly apart, full body picture, fitted shirt, oversized pants, hair up, one person, no mirror reflection"
    },
    {
        "image": "dataset/tooiin/IMG_0811_HEIC.jpg",
        "text": "side profile of the person, background contains objects, shirt has the same color as the back, pants have the same color as the back, arms close to body, closed legs, full body picture, fitted shirt, fitted pants, hair up, one person, no mirror reflection"
    },
    {
        "image": "dataset/tooiin/IMG_0812_HEIC.jpg",
        "text": "side profile of the person, background contains objects, shirt has the same color as the back, pants have the same color as the back, arms close to body, closed legs, full body picture, fitted shirt, fitted pants, hair up, one person, no mirror reflection"
    },
    {
        "image": "dataset/tooiin/IMG_0815_HEIC.jpg",
        "text": "front profile of the person, background contains objects, shirt has the same color as the back, pants have the same color as the back, arms away from the body, legs slightly apart, full body picture, fitted shirt, oversized pants, hair up, one person, no mirror reflection"
    },
    {
        "image": "dataset/tooiin/IMG_0817_HEIC.jpg",
        "text": "side profile of the person, background contains objects, the shirt's color is different from the back, pants have the same color as the back, arms close to body, closed legs, full body picture, fitted shirt, fitted pants, hair up, one person, no mirror reflection"
    },
    {
        "image": "dataset/tooiin/IMG_0818_HEIC.jpg",
        "text": "side profile of the person, background contains objects, the shirt's color is different from the back, pants have the same color as the back, arms close to body, closed legs, full body picture, fitted shirt, fitted pants, hair up, one person, no mirror reflection"
    },
    {
        "image": "dataset/tooiin/IMG_0821_HEIC.jpg",
        "text": "front profile of the person, background contains objects, the shirt's color is different from the back, pants' color is different from the back, arms away from the body, legs slightly apart, full body picture, fitted shirt, oversized pants, hair up, one person, mirror reflection"
    },
    {
        "image": "dataset/tooiin/IMG_0823_HEIC.jpg",
        "text": "side profile of the person, background contains objects, the shirt's color is different from the back, pants' color is different from the back, arms close to body, closed legs, full body picture, fitted shirt, fitted pants, hair up, one person, no mirror reflection"
    }, 
   {
        "image": "dataset/tooiin/IMG_0824_HEIC.jpg",
        "text": "side profile of the person, background contains objects, the shirt's color is different from the back, pants' color is different from the back, arms close to body, closed legs, full body picture, fitted shirt, fitted pants, hair up, one person, mirror reflection"
    },
    {
        "image": "dataset/tooiin/IMG_0829_HEIC.jpg",
        "text": "front profile of the person, background contains objects, the shirt's color is different from the back, pants' color is different from the back, arms away from the body, legs slightly apart, full body picture, fitted shirt, oversized pants, hair up, one person, no mirror reflection"
    }, 
   {
        "image": "dataset/tooiin/IMG_0832_HEIC.jpg",
        "text": "side profile of the person, background contains objects, the shirt's color is different from the back, pants' color is different from the back, arms close to body, closed legs, full body picture, oversized shirt, oversized pants, hair up, one person, no mirror reflection"
    },
   {
        "image": "dataset/tooiin/IMG_0834_HEIC.jpg",
        "text": "side profile of the person, background contains objects, the shirt's color is different from the back, pants' color is different from the back, arms close to body, closed legs, full body picture, oversized shirt, oversized pants, hair up, one person, no mirror reflection"
    },
    {
        "image": "dataset/tooiin/IMG_0839_HEIC.jpg",
        "text": "front profile of the person, clean and blank background, the shirt's color is different from the back, pants' color is different from the back, arms away from the body, legs slightly apart, full body picture, fitted shirt, oversized pants, hair up, one person, no mirror reflection"
    }, 
   {
        "image": "dataset/tooiin/IMG_0841_HEIC.jpg",
        "text": "side profile of the person, clean and blank background, the shirt's color is different from the back, pants' color is different from the back, arms close to body, closed legs, full body picture, oversized shirt, oversized pants, hair up, one person, no mirror reflection"
    },
   {
        "image": "dataset/tooiin/IMG_0842_HEIC.jpg",
        "text": "side profile of the person, clean and blank background, the shirt's color is different from the back, pants' color is different from the back, arms close to body, closed legs, full body picture, oversized shirt, oversized pants, hair up, one person, no mirror reflection"
    },
    {
        "image": "dataset/tooiin/IMG_0845_HEIC.jpg",
        "text": "front profile of the person, background contains objects, the shirt's color is different from the back, pants' color is different from the back, arms away from the body, legs slightly apart, full body picture, fitted shirt, oversized pants, hair up, one person, no mirror reflection"
    }, 
   {
        "image": "dataset/tooiin/IMG_0847_HEIC.jpg",
        "text": "side profile of the person, background contains objects, the shirt's color is different from the back, pants' color is different from the back, arms close to body, closed legs, full body picture, oversized shirt, oversized pants, hair up, one person, no mirror reflection"
    },
    {
        "image": "dataset/tooiin/IMG_0851_HEIC.jpg",
        "text": "front profile of the person, background contains objects, the shirt's color is different from the back, pants' color is different from the back, arms away from the body, legs slightly apart, full body picture, fitted shirt, oversized pants, hair up, one person, no mirror reflection"
    }, 
   {
        "image": "dataset/tooiin/IMG_0853_HEIC.jpg",
        "text": "side profile of the person, background contains objects, the shirt's color is different from the back, pants' color is different from the back, arms close to body, closed legs, full body picture, oversized shirt, oversized pants, hair up, one person, no mirror reflection"
    },
   {
        "image": "dataset/tooiin/IMG_0854_HEIC.jpg",
        "text": "side profile of the person, background contains objects, the shirt's color is different from the back, pants' color is different from the back, arms close to body, closed legs, full body picture, oversized shirt, oversized pants, hair up, one person, no mirror reflection"
    },
    {
        "image": "dataset/tooiin/IMG_0857_HEIC.jpg",
        "text": "front profile of the person, clean and blank background, the shirt's color is different from the back, pants' color is different from the back, arms away from the body, legs slightly apart, full body picture, fitted shirt, oversized pants, hair up, one person, no mirror reflection"
    }, 
   {
        "image": "dataset/tooiin/IMG_0859_HEIC.jpg",
        "text": "side profile of the person, clean and blank background, the shirt's color is different from the back, pants' color is different from the back, arms close to body, closed legs, full body picture, oversized shirt, oversized pants, hair up, one person, no mirror reflection"
    },
   {
        "image": "dataset/tooiin/IMG_0860_HEIC.jpg",
        "text": "side profile of the person, clean and blank background, the shirt's color is different from the back, pants' color is different from the back, arms close to body, closed legs, full body picture, oversized shirt, oversized pants, hair up, one person, no mirror reflection"
    },
    #--------------welyne data
    {
        "image": "dataset/welyne data/1.png",
        "text": "front profile of the person, clean and blank background, the shirt's color is different from the back, pants' color is different from the back, arms away from the body, legs slightly apart, full body picture, oversized shirt, fitted pants, hair down, one person, no mirror reflection"
    }, 
    {
        "image": "dataset/welyne data/2.png",
        "text": "side profile of the person, clean and blank background, the shirt's color is different from the back, pants' color is different from the back, arms close to body, closed legs, full body picture, fitted shirt, fitted pants, hair down, one person, no mirror reflection"
    }, 
    {
        "image": "dataset/welyne data/3.png",
        "text": "front profile of the person, background contains objects, the shirt's color is different from the back, pants' color is different from the back, arms away from the body, legs slightly apart, full body picture, oversized shirt, oversized pants, hair up, one person, no mirror reflection"
    }, 
   {
        "image": "dataset/welyne data/4.png",
        "text": "side profile of the person, background contains objects, the shirt's color is different from the back, pants' color is different from the back, arms close to body, closed legs, full body picture, oversized shirt, oversized pants, hair up, one person, no mirror reflection"
    },
    {
        "image": "dataset/welyne data/5.png",
        "text": "front profile of the person, clean and blank background, the shirt's color is different from the back, pants' color is different from the back, arms away from the body, legs slightly apart, full body picture, fitted shirt, oversized pants, hair up, one person, no mirror reflection"
    }, 
   {
        "image": "dataset/welyne data/6.png",
        "text": "side profile of the person, clean and blank background, the shirt's color is different from the back, pants' color is different from the back, arms away from the body, closed legs, full body picture, fitted shirt, oversized pants, hair up, one person, no mirror reflection"
    },
    {
        "image": "dataset/welyne data/7.png",
        "text": "front profile of the person, background contains objects, the shirt's color is different from the back, pants' color is different from the back, arms away from the body, legs slightly apart, full body picture, fitted shirt, fitted pants, hair up, one person, no mirror reflection"
    }, 
   {
        "image": "dataset/welyne data/8.png",
        "text": "side profile of the person, background contains objects, the shirt's color is different from the back, pants' color is different from the back, arms close to body, closed legs, full body picture, fitted shirt, fitted pants, hair up, one person, no mirror reflection"
    },
    {
        "image": "dataset/welyne data/9.png",
        "text": "front profile of the person, background contains objects, the shirt's color is different from the back, pants' color is different from the back, arms away from the body, legs slightly apart, full body picture, oversized shirt, oversized pants, hair up, one person, no mirror reflection"
    }, 
   {
        "image": "dataset/welyne data/10.png",
        "text": "side profile of the person, background contains objects, the shirt's color is different from the back, pants' color is different from the back, arms close to body, closed legs, full body picture, fitted shirt, oversized pants, hair up, one person, no mirror reflection"
    },
    {
        "image": "dataset/welyne data/11.jpeg",
        "text": "front profile of the person, background contains objects, the shirt's color is different from the back, pants' color is different from the back, arms away from the body, legs slightly apart, full body picture, oversized shirt, oversized pants, hair up, one person, no mirror reflection"
    },
   {
        "image": "dataset/welyne data/12.jpeg",
        "text": "side profile of the person, background contains objects, the shirt's color is different from the back, pants' color is different from the back, arms close to body, closed legs, not full body picture, oversized shirt, oversized pants, hair up, one person, no mirror reflection"
    },
   {
        "image": "dataset/welyne data/13.jpeg",
        "text": "side profile of the person, background contains objects, the shirt's color is different from the back, pants' color is different from the back, arms away from the body, closed legs, full body picture, oversized shirt, oversized pants, hair up, one person, no mirror reflection"
    },
    {
        "image": "dataset/welyne data/14.jpeg",
        "text": "front profile of the person, background contains objects, the shirt's color is different from the back, pants' color is different from the back, arms away from the body, legs slightly apart, full body picture, fitted shirt, oversized pants, hair up, one person, no mirror reflection"
    },
    {
        "image": "dataset/welyne data/15.jpeg",
        "text": "front profile of the person, background contains objects, the shirt's color is different from the back, pants' color is different from the back, arms away from the body, legs slightly apart, full body picture, oversized shirt, oversized pants, hair up, one person, no mirror reflection"
    },
     #--------------with_bg
     {
        "image": "dataset/with_bg/1.png",
        "text": "front profile of the person, background contains objects, the shirt's color is different from the back, pants' color is different from the back, arms close to body, legs slightly apart, full body picture, oversized shirt, fitted pants, hair down, one person, no mirror reflection"
    },
     {
        "image": "dataset/with_bg/2.png",
        "text": "side profile of the person, background contains objects, the shirt's color is different from the back, pants' color is different from the back, arms close to body, legs slightly apart, full body picture, oversized shirt, fitted pants, hair down, one person, no mirror reflection"
    },
     {
        "image": "dataset/with_bg/3.png",
        "text": "front profile of the person, background contains objects, the shirt's color is different from the back, pants' color is different from the back, arms close to body, closed legs, full body picture, fitted shirt, fitted pants, hair up, one person, no mirror reflection"
    },
     {
        "image": "dataset/with_bg/4.png",
        "text": "side profile of the person, background contains objects, the shirt's color is different from the back, pants' color is different from the back, arms close to body, closed legs, full body picture, fitted shirt, fitted pants, hair up, one person, no mirror reflection"
    },
     {
        "image": "dataset/with_bg/6.png",
        "text": "side profile of the person, background contains objects, the shirt's color is different from the back, pants' color is different from the back, arms close to body, legs slightly apart, full body picture, fitted shirt, fitted pants, hair down, one person, no mirror reflection"
    },
     {
        "image": "dataset/with_bg/7.png",
        "text": "front profile of the person, background contains objects, the shirt's color is different from the back, pants' color is different from the back, arms close to body, legs slightly apart, full body picture, fitted shirt, fitted pants, hair down, one person, no mirror reflection"
    },
     {
        "image": "dataset/with_bg/9.png",
        "text": "side profile of the person, background contains objects, the shirt's color is different from the back, pants' color is different from the back, arms away from the body, legs slightly apart, full body picture, fitted shirt, fitted pants, hair up, one person, no mirror reflection"
    },
     {
        "image": "dataset/with_bg/10.png",
        "text": "front profile of the person, background contains objects, the shirt's color is different from the back, pants' color is different from the back, arms away from the body, legs slightly apart, full body picture, fitted shirt, fitted pants, hair down, one person, no mirror reflection"
    }
    ,
     {
        "image": "dataset/with_bg/11.png",
        "text": "side profile of the person, background contains objects, the shirt's color is different from the back, pants' color is different from the back, arms close to body, legs slightly apart, full body picture, fitted shirt, fitted pants, hair down, one person, no mirror reflection"
    },
     {
        "image": "dataset/with_bg/12.png",
        "text": "front profile of the person, background contains objects, the shirt's color is different from the back, pants' color is different from the back, arms close to body, legs closed, full body picture, fitted shirt, fitted pants, hair down, one person, no mirror reflection"
    },
     {
        "image": "dataset/with_bg/13.png",
        "text": "side profile of the person, background contains objects, the shirt's color is different from the back, pants' color is different from the back, arms close to body, legs closed, full body picture, fitted shirt, fitted pants, hair up, one person, no mirror reflection"
    },
     {
        "image": "dataset/with_bg/14.png",
        "text": "front profile of the person, background contains objects, the shirt's color is different from the back, pants' color is different from the back, arms close to body, legs closed, full body picture, fitted shirt, fitted pants, hair up, one person, no mirror reflection"
    },
     {
        "image": "dataset/with_bg/15.png",
        "text": "side profile of the person, background contains objects, the shirt's color is different from the back, pants' color is different from the back, arms close to body, legs closed, full body picture, fitted shirt, fitted pants, hair up, one person, no mirror reflection"
    },
     {
        "image": "dataset/with_bg/16.png",
        "text": "front profile of the person, background contains objects, the shirt's color is different from the back, pants' color is different from the back, arms close to body, legs closed, full body picture, fitted shirt, fitted pants, hair down, one person, no mirror reflection"
    },
     {
        "image": "dataset/with_bg/17.png",
        "text": "side profile of the person, background contains objects, the shirt's color is different from the back, pants' color is different from the back, arms close to body, legs closed, full body picture, fitted shirt, fitted pants, hair down, one person, no mirror reflection"
    },
     {
        "image": "dataset/with_bg/18.png",
        "text": "front profile of the person, background contains objects, the shirt's color is different from the back, pants' color is different from the back, arms close to body, legs closed, full body picture, fitted shirt, fitted pants, hair down, one person, no mirror reflection"
    },
     {
        "image": "dataset/with_bg/19.png",
        "text": "front profile of the person, background contains objects, the shirt's color is different from the back, pants' color is different from the back, arms close to body, legs closed, full body picture, fitted shirt, oversized pants, hair down, one person, no mirror reflection"
    },
     {
        "image": "dataset/with_bg/20.png",
        "text": "side profile of the person, background contains objects, the shirt's color is different from the back, pants' color is different from the back, arms close to body, legs slightly apart, full body picture, fitted shirt, fitted pants, hair down, one person, no mirror reflection"
    },
     {
        "image": "dataset/with_bg/21.png",
        "text": "front profile of the person, background contains objects, the shirt's color is different from the back, pants' color is different from the back, arms close to body, legs slightly apart, full body picture,fitted shirt, fitted pants, hair down, one person, no mirror reflection"
    },
     {
        "image": "dataset/with_bg/22.png",
        "text": "side profile of the person, background contains objects, the shirt's color is different from the back, pants' color is different from the back, arms close to body, legs slightly apart, full body picture, fitted shirt, fitted pants, hair down, one person, no mirror reflection"
    },
     #--------------extracted_images

     {
        "image": "dataset/extracted_images/image_1021_front.png",
        "text": "front profile of the person, background contains objects, the shirt's color is different from the back, pants' color is different from the back, arms away from body, legs slightly apart, full body picture, fitted shirt, oversized pants, hair up, one person, no mirror reflection"
    },
      {
        "image": "dataset/extracted_images/image_1021_side.png",
        "text": "side profile of the person, background contains objects, the shirt's color is different from the back, pants' color is different from the back, arms away from body, legs slightly apart, full body picture, fitted shirt, oversized pants, hair up, one person, no mirror reflection"
    },
    {
        "image": "dataset/extracted_images/image_1024_front.png",
        "text": "front profile of the person, background contains objects, the shirt's color is different from the back, pants' color is different from the back, arms away from body, legs slightly apart, full body picture, oversized shirt, fitted pants, hair up, one person, no mirror reflection"
    },
     {
        "image": "dataset/extracted_images/image_1024_side.png",
        "text": "side profile of the person, background contains objects, the shirt's color is different from the back, pants' color is different from the back, arms close to body, legs closed, full body picture, oversized shirt, fitted pants, hair up, one person, no mirror reflection"
    },
        {
        "image": "dataset/extracted_images/image_1025_front.png",
        "text": "front profile of the person, clean and blank background, the shirt's color is different from the back, pants' color is different from the back, arms away from body, legs slightly apart, full body picture, fitted shirt, fitted pants, hair up, one person, no mirror reflection"
    },  
    {
        "image": "dataset/extracted_images/image_1025_side.png",
        "text": "front profile of the person, clean and blank background, the shirt's color is different from the back, pants' color is different from the back, arms close to body, legs slightly apart, full body picture, fitted shirt, fitted pants, hair up, one person, no mirror reflection"
    },  
          {
        "image": "dataset/extracted_images/image_1031_front.png",
        "text": "front profile of the person, background contains objects, the shirt's color is different from the back, pants' color is different from the back, arms away from the body, legs slightly apart, full body picture, oversized shirt, oversized pants, hair up, one person, no mirror reflection"
    },
   {
        "image": "dataset/extracted_images/image_1031_side.png",
        "text": "side profile of the person, background contains objects, the shirt's color is different from the back, pants' color is different from the back, arms close to body, closed legs, not full body picture, oversized shirt, oversized pants, hair up, one person, no mirror reflection"
    },
    {
        "image": "dataset/extracted_images/image_1064_front.png",
        "text": "front profile of the person, background contains objects, the shirt's color is different from the back, pants' color is different from the back, arms away from the body, legs slightly apart , full body picture, oversized shirt, fitted pants, hair up, one person, no mirror reflection"
    },
      {
        "image": "dataset/extracted_images/image_1064_side.png",
        "text": "side profile of the person, background contains objects, the shirt's color is different from the back, pants' color is different from the back, arms close to body, closed legs , full body picture, oversized shirt, fitted pants, hair up, one person, no mirror reflection"
    },
      {
        "image": "dataset/extracted_images/image_1067_front.png",
        "text": "front profile of the person, background contains objects, the shirt's color is different from the back, pants' color is different from the back, arms away from the body, legs slightly apart , full body picture, oversized shirt, oversized pants, hair up, one person, no mirror reflection"
    },
      {
        "image": "dataset/extracted_images/image_1067_side.png",
        "text": "side profile of the person, background contains objects, the shirt's color is different from the back, pants' color is different from the back, arms close to body, legs slightly apart , full body picture, oversized shirt, oversized pants, hair up, one person, no mirror reflection"
    },
      {
        "image": "dataset/extracted_images/image_1070_front.png",
        "text": "front profile of the person, background contains objects, the shirt's color is different from the back, pants' color is different from the back, arms away from the body, legs slightly apart, full body picture, oversized shirt, fitted pants, hair up, one person, no mirror reflection"
    },
     {
        "image": "dataset/extracted_images/image_1070_side.png",
        "text": "side profile of the person, background contains objects, the shirt's color is different from the back, pants' color is different from the back, arms close to body, legs slightly apart, full body picture, oversized shirt, fitted pants, hair up, one person, no mirror reflection"
    },
      {
        "image": "dataset/extracted_images/image_1072_side.png",
        "text": "side profile of the person, background contains objects, the shirt's color is different from the back, pants' color is different from the back, arms close to body, legs slightly apart, full body picture, oversized shirt, fitted pants, hair up, one person, no mirror reflection"
    },
      {
        "image": "dataset/extracted_images/image_1076_front.png",
        "text": "front profile of the person, background contains objects, the shirt's color is different from the back, pants' color is different from the back, arms away from the body, legs slightly apart, full body picture, oversized shirt, oversized pants, hair up, one person, no mirror reflection"
    },
        {
        "image": "dataset/extracted_images/image_1076_side.png",
        "text": "side profile of the person, background contains objects, the shirt's color is different from the back, pants' color is different from the back, arms close to the body, legs slightly apart, full body picture, oversized shirt, fitted pants, hair up, one person, no mirror reflection"
    },
          {
        "image": "dataset/extracted_images/image_1084_front.png",
        "text": "front profile of the person, background contains objects, the shirt's color is different from the back, pants' color is different from the back, arms away from the body, legs slightly apart, full body picture, oversized shirt, oversized pants, hair up, one person, no mirror reflection"
    },
     {
        "image": "dataset/extracted_images/image_1084_side.png",
        "text": "side profile of the person, background contains objects, the shirt's color is different from the back, pants' color is different from the back, arms close to body, legs slightly apart, full body picture, oversized shirt, oversized pants, hair up, one person, no mirror reflection"
    }, 
    {
        "image": "dataset/extracted_images/image_1086_front.png",
        "text": "front profile of the person, background contains objects, the shirt's color is different from the back, pants' color is different from the back, arms away from the body, legs slightly apart, not full body picture, fitted shirt, oversized pants, hair up, one person, no mirror reflection"
    },  
  {
        "image": "dataset/extracted_images/image_1086_side.png",
        "text": "side profile of the person, background contains objects, the shirt's color is different from the back, pants' color is different from the back, arms close to body, legs slightly apart, not full body picture, fitted shirt, oversized pants, hair up, one person, no mirror reflection"
    },  
    {
        "image": "dataset/extracted_images/image_1088_front.png",
        "text": "front profile of the person, background contains objects, the shirt's color is the same as the back, pants' color is different from the back, arms away from the body, legs slightly apart, full body picture, fitted shirt, fitted pants, hair down, one person, no mirror reflection"
    }, 
     {
        "image": "dataset/extracted_images/image_1088_side.png",
        "text": "side profile of the person, background contains objects, the shirt's color is the same as the back, pants' color is different from the back, arms close to body, closed legs , full body picture, fitted shirt, fitted pants, hair down, one person, no mirror reflection"
    },  
       {
        "image": "dataset/extracted_images/image_1090_front.png",
        "text": "front profile of the person, background contains objects, the shirt's color is different from the back, pants' color is different from the back, arms away from the body, legs slightly apart, full body picture, oversized shirt, fitted pants, hair up, one person, no mirror reflection"
    },
      {
        "image": "dataset/extracted_images/image_1090_side.png",
        "text": "side profile of the person, background contains objects, the shirt's color is different from the back, pants' color is different from the back, arms close to body, closed legs , full body picture, fitted shirt, fitted pants, hair down, one person, no mirror reflection"
    },        
     {
        "image": "dataset/extracted_images/image_1091_front.png",
        "text": "front profile of the person, background contains objects, the shirt's color is different from the back, pants' color is different from the back, arms away from the body, legs slightly apart, not full body picture, oversized shirt,oversized pants, hair up, more than one person, no mirror reflection"
    },
     {
        "image": "dataset/extracted_images/image_1091_side.png",
        "text": "side profile of the person, background contains objects, the shirt's color is different from the back, pants' color is different from the back, arms away from the body, legs slightly apart, not full body picture, oversized shirt, oversized pants, hair up, more than one person, no mirror reflection"
    },    
     {
        "image": "dataset/extracted_images/image_1093_front.png",
        "text": "front profile of the person, background contains objects, the shirt's color is the same as the back, pants' color is different from the back, arms away from the body, legs slightly apart, full body picture, fitted shirt, oversized pants, hair up, one person, no mirror reflection"
    },   
    {
        "image": "dataset/extracted_images/image_1093_side.png",
        "text": "side profile of the person, background contains objects, the shirt's color is different from the back, pants' color is different from the back, arms away from the body, legs slightly apart, full body picture, fitted shirt, oversized pants, hair up, one person, no mirror reflection"
    },
    {
        "image": "dataset/extracted_images/image_1095_front.png",
        "text": "front profile of the person, background contains objects, the shirt's color is the same as the back, pants' color is the same as the back, arms away from the body, legs slightly apart, full body picture, oversized shirt, oversized pants, hair up, more than one person, no mirror reflection"
    },  
    {
        "image": "dataset/extracted_images/image_1095_side.png",
        "text": "side profile of the person, background contains objects, the shirt's color is the same as the back, pants' color is the same as the back, arms away from the body, legs slightly apart, not full body picture, oversized shirt, oversized pants, hair up, more than one person, no mirror reflection"
    }, 
      {
        "image": "dataset/extracted_images/image_1106_front.png",
        "text": "front profile of the person, background contains objects, the shirt's color is different from the back, pants' color is different from the back, arms away from the body, legs slightly apart, full body picture, oversized shirt, oversized pants, hair down, one person, no mirror reflection"
    }, 
    {
        "image": "dataset/extracted_images/image_1106_side.png",
        "text": "side profile of the person, background contains objects, the shirt's color is different from the back, pants' color is different from the back, arms close to body, legs slightly apart, full body picture, oversized shirt, oversized pants, hair down, one person, no mirror reflection"
    }, 
     {
        "image": "dataset/extracted_images/image_1211_front.png",
        "text": "front profile of the person, background contains objects, the shirt's color is different from the back, pants' color is different from the back, arms away from the body, legs slightly apart, full body picture, oversized shirt, fitted pants, hair up, one person, no mirror reflection"
        
    }, 
     {
        "image": "dataset/extracted_images/image_1211_side.png",
        "text": "side profile of the person, background contains objects, the shirt's color is different from the back, pants' color is different from the back, arms close to body, closed legs, full body picture, oversized shirt, fitted pants, hair down, one person, no mirror reflection"
        
    },
     {
        "image": "dataset/extracted_images/image_1214_front.png",
        "text": "front profile of the person, background contains objects, the shirt's color is different from the back, pants' color is different from the back, arms away from the body, legs slightly apart, full body picture, fitted shirt, oversized pants, hair down, one person, no mirror reflection"
        
    },  
     {
        "image": "dataset/extracted_images/image_1214_side.png",
        "text": "side profile of the person, background contains objects, the shirt's color is different from the back, pants' color is different from the back, arms away from the body, closed legs , full body picture, oversized shirt, fitted pants, hair down, one person, no mirror reflection"
        
    },  
     {
        "image": "dataset/extracted_images/image_1217_front.png",
        "text": "front profile of the person, background contains objects, the shirt's color is different from the back, pants' color is different from the back, arms away from the body, legs slightly apart , full body picture, oversized shirt, fitted pants, hair up, one person, no mirror reflection"
        
    },  
      {
        "image": "dataset/extracted_images/image_1217_side.png",
        "text": "side profile of the person, background contains objects, the shirt's color is different from the back, pants' color is different from the back, arms close to body, legs slightly apart , full body picture, oversized shirt, fitted pants, hair up, one person, no mirror reflection"
        
    },  
       {
        "image": "dataset/extracted_images/image_1218_front.png",
        "text": "front profile of the person, background contains objects, the shirt's color is different from the back, pants' color is different from the back, arms away from the body, legs slightly apart , full body picture, fitted shirt, fitted pants, hair up, one person, no mirror reflection"
        
    },  
        {
        "image": "dataset/extracted_images/image_1218_side.png",
        "text": "side profile of the person, background contains objects, the shirt's color is different from the back, pants' color is different from the back, arms close to body, legs slightly apart , full body picture, fitted shirt, fitted pants, hair up, one person, no mirror reflection"
        
        
    },  
         {
        "image": "dataset/extracted_images/image_1247_front.png",
        "text": "front profile of the person, background contains objects, the shirt's color is different from the back, pants' color is different from the back, arms away from the body, legs slightly apart , full body picture, fitted shirt, fitted pants, hair up, one person, no mirror reflection"
        
        
    },  
          {
        "image": "dataset/extracted_images/image_1247_side.png",
        "text": "side profile of the person, background contains objects, the shirt's color is different from the back, pants' color is different from the back, arms close to body, closed legs , full body picture, fitted shirt, fitted pants, hair up, one person, no mirror reflection"
        
        
    }, 
           {
        "image": "dataset/extracted_images/image_1342_front.png",
        "text": "front profile of the person, background contains objects, the shirt's color is different from the back, pants' color is different from the back, arms away from the body, legs slightly apart , full body picture, fitted shirt, oversized pants, hair up, one person, no mirror reflection"
        
     },   
           
           {
        "image": "dataset/extracted_images/image_1342_side.png",
        "text": "side profile of the person, background contains objects, the shirt's color is different from the back, pants' color is different from the back, arms away from the body, closed legs  , full body picture, oversized shirt, fitted pants, hair up, one person, no mirror reflection"
        
        
        
    },  
           
           {
        "image": "dataset/extracted_images/image_1348_front.png",
        "text": "front profile of the person, background contains objects, the shirt's color is different from the back, pants' color is  the same as the  back, arms close to body, legs slightly apart , full body picture, fitted shirt, oversized pants, hair up, more than one person, no mirror reflection"
        
        
        
    },   
                {
        "image": "dataset/extracted_images/image_1348_side.png",
        "text": "side profile of the person, background contains objects, the shirt's color is different from the back, pants' color is different from the back, arms away from the body, legs slightly apart , full body picture, oversized shirt, oversized pants, hair up, one person, no mirror reflection"
            
    } ,
    
                {
        "image": "dataset/extracted_images/image_1349_front.png",
        "text": "front profile of the person, background contains objects, the shirt's color is different from the back, pants' color is different from the back, arms away from the body, legs slightly apart , full body picture, oversized shirt, oversized pants, hair up, one person, no mirror reflection"
        
    },   
                {
        "image": "dataset/extracted_images/image_1349_side.png",
        "text": "side profile of the person, background contains objects, the shirt's color is different from the back, pants' color is different from the back, arms close to body, legs slightly apart , full body picture, oversized shirt, oversized pants, hair up, one person, no mirror reflection"
        
        
        
    } ,   
                {
        "image": "dataset/extracted_images/image_1353_front.png",
        "text": "front profile of the person, background contains objects, shirt has the same color as the back, pants' color is different from the back, arms close to body, legs slightly apart , full body picture, oversized shirt, oversized pants, hair down, one person, no mirror reflection"
        
        
        
    },   
                {
        "image": "dataset/extracted_images/image_1353_side.png",
        "text": "side profile of the person, background contains objects, the shirt's color is the different from  the back, pants' color is different from the back, arms away from the body, legs slightly apart , full body picture, oversized shirt, oversized pants, hair down, one person, no mirror reflection"
        
        
        
    } ,   
                {
        "image": "dataset/extracted_images/image_1360_front.png",
        "text": "front profile of the person, background contains objects, the shirt's color is the diffreent from the back, pants' color is different from the back, arms away from the body, legs slightly apart , full body picture, oversized shirt, oversized pants, hair down, one person, no mirror reflection"
        
        
        
    } ,   
                {
        "image": "dataset/extracted_images/image_1360_side.png",
        "text": "side profile of the person, background contains objects, the shirt's color is the diffreent from the back, pants' color is different from the back, arms close to body, legs slightly apart , full body picture, oversized shirt, oversized pants, hair down, one person, no mirror reflection"
        
        
        
    },   
                {
        "image": "dataset/extracted_images/image_1362_front.png",
        "text": "front profile of the person, background contains objects, the shirt's color is the diffreent from the back, pants' color is different from the back, arms away from the body, legs slightly apart , full body picture, fitted shirt, fitted pants, hair down, one person, no mirror reflection"
        
        
        
    },   
                {
        "image": "dataset/extracted_images/image_1362_side.png",
        "text": "side profile of the person, background contains objects, the shirt's color is the diffreent from the back, pants have the same color as the back, arms close to body, legs slightly apart , full body picture, fitted shirt, fitted pants, hair down, one person, no mirror reflection"
        
        
        
    }    ,   
                {
        "image": "dataset/extracted_images/image_1364_front.png",
        "text": "front profile of the person, background contains objects, the shirt's color is the diffreent from the back, pants' color is different from the back, arms away from the body, legs slightly apart , full body picture, oversized shirt, oversized pants, hair up, one person, no mirror reflection"
        
        
        
    }   ,   
                {
        "image": "dataset/extracted_images/image_1364_side.png",
        "text": "side profile of the person, background contains objects, the shirt's color is the diffreent from the back, pants' color is different from the back, arms close to body, legs slightly apart , full body picture, oversized shirt, oversized pants, hair up, one person, no mirror reflection"
        
        
        
    }    ,   
                {
        "image": "dataset/extracted_images/image_1371_front.png",
        "text": "front profile of the person, background contains objects, the shirt's color is the diffreent from the back, pants' color is different from the back, arms away from the body, legs slightly apart , full body picture, oversized shirt, oversized pants, hair up, one person, no mirror reflection"
        
        
        
    }    ,   
                {
        "image": "dataset/extracted_images/image_1371_side.png",
        "text": "side profile of the person, background contains objects, the shirt's color is the diffreent from the back, pants' color is different from the back, arms close to body, closed legs  , full body picture, oversized shirt, oversized pants, hair up, one person, no mirror reflection"
        
        
        
    }   ,   
                {
        "image": "dataset/extracted_images/image_1500_front.png",
        "text": "front profile of the person, background contains objects, the shirt's color is the diffreent from the back, pants' color is different from the back, arms away from the body,  legs slightly apart , full body picture, oversized shirt, oversized pants, hair up, more than one person, no mirror reflection"
        
        
        
    }  ,   
                {
        "image": "dataset/extracted_images/image_1500_side.png",
        "text": "side profile of the person, background contains objects, the shirt's color is the diffreent from the back, pants' color is different from the back, arms close to body,  legs slightly apart , not full body picture, oversized shirt, oversized pants, hair down, one person, no mirror reflection"
        
        
        
    }  ,   
                {
        "image": "dataset/extracted_images/image_1503_front.png",
        "text": "front profile of the person, background contains objects, shirt has the same color as the back, pants have the same color as the back, arms away from the body,  legs slightly apart ,  full body picture, oversized shirt, oversized pants, hair up, more than one person, no mirror reflection"
        
        
        
    }  ,   
                {
        "image": "dataset/extracted_images/image_1503_side.png",
        "text": "side profile of the person, background contains objects, shirt has the same color as the back, pants have the same color as the back, arms close to body,  legs slightly apart ,  full body picture, oversized shirt, oversized pants, hair up, more than one person, no mirror reflection"
        
        
        
    }     ,   
                {
        "image": "dataset/extracted_images/image_1505_front.png",
        "text": "front profile of the person, background contains objects, shirt has the same color as the back, pants have the same color as the back, arms away from the body,  legs slightly apart ,  full body picture, oversized shirt, oversized pants, hair up, more than one person, no mirror reflection"
        
        
        
    }  ,   
                {
        "image": "dataset/extracted_images/image_1505_side.png",
        "text": "side profile of the person, background contains objects, shirt has the same color as the back, pants' color is different from the back, arms close to body,  legs slightly apart ,  full body picture, oversized shirt, oversized pants, hair up, more than one person, no mirror reflection"
        
        
        
    }  ,   
                {
        "image": "dataset/extracted_images/image_1507_front.png",
        "text": "front profile of the person, background contains objects, the shirt's color is different from the back, pants' color is different from the back, arms away from the body,  legs slightly apart ,  full body picture, fitted shirt, oversized pants, hair up,  one person, no mirror reflection"
        
        
        
    } ,   
                {
        "image": "dataset/extracted_images/image_1507_side.png",
        "text": "side profile of the person, background contains objects, the shirt's color is different from the back, pants' color is different from the back, arms close to body,  legs slightly apart ,  full body picture, fitted shirt, oversized pants, hair up,  one person, no mirror reflection"
        
        
        
    },   
                {
        "image": "dataset/extracted_images/image_1575_front.png",
        "text": "front profile of the person, background contains objects, the shirt's color is different from the back, pants' color is different from the back, arms away from the body,  legs slightly apart ,  full body picture, fitted shirt, oversized pants, hair down,  one person, no mirror reflection"
        
        
        
    } ,        
                {
        "image": "dataset/extracted_images/image_1575_side.png",
        "text": "side profile of the person, background contains objects, the shirt's color is different from the back, pants' color is different from the back, arms away from the body,  legs slightly apart ,  full body picture, fitted shirt, oversized pants, hair down,  one person, no mirror reflection"
        
        
        
    } ,
      {
        "image": "dataset/extracted_images/image_1730_front.png",
        "text": "front profile of the person, clean and blank background, the shirt's color is different from the back, pants' color is different from the back, arms away from the body,  legs slightly apart ,  full body picture, oversized shirt, fitted pants, hair up,  one person, no mirror reflection"
        
        
        
    } ,   
     {
        "image": "dataset/extracted_images/image_1730_side.png",
        "text": "side profile of the person, clean and blank background, the shirt's color is different from the back, pants' color is different from the back, arms close to body, closed legs  ,  full body picture, oversized shirt, fitted pants, hair up,  one person, no mirror reflection"
        
        
        
    } , 
    {
        "image": "dataset/extracted_images/image_1731_front.png",
        "text": "front profile of the person, background contains objects, the shirt's color is different from the back, pants' color is different from the back, arms away from the body, legs slightly apart  ,  full body picture, fitted shirt, oversized pants, hair up,  one person, no mirror reflection"
        
        
        
    } ,
    {
        "image": "dataset/extracted_images/image_1731_side.png",
        "text": "side profile of the person, background contains objects, the shirt's color is different from the back, pants' color is different from the back, arms away from the body, legs slightly apart  ,  full body picture, oversized shirt, oversized pants, hair up,  one person, no mirror reflection"
        
        
        
    } ,   
      {
        "image": "dataset/extracted_images/image_1750_front.png",
        "text": "front profile of the person, background contains objects, the shirt's color is different from the back, pants have the same color as the back, arms away from the body, legs slightly apart  ,  full body picture, fitted shirt, fitted pants, hair up,  one person, no mirror reflection"
        
        
        
    } ,
    {
        "image": "dataset/extracted_images/image_1750_side.png",
        "text": "side profile of the person, background contains objects, shirt has the same color as the back, pants have the same color as the back, arms close to body, legs slightly apart  ,  full body picture, fitted shirt, fitted pants, hair up,  one person, no mirror reflection"
        
        
        
    } ,
    {
        "image": "dataset/extracted_images/image_1766_front.png",
        "text": "front profile of the person, background contains objects, the shirt's color is different from the back, pants' color is different from the back, arms away from the body, legs slightly apart  ,  not full body picture, fitted shirt, fitted pants, hair down,  one person, no mirror reflection"
        
        
        
    } ,
    {
        "image": "dataset/extracted_images/image_1766_side.png",
        "text": "side profile of the person, background contains objects, the shirt's color is different from the back, pants' color is different from the back, arms close to body, legs slightly apart  ,  full body picture, oversized shirt, oversized pants, hair down,  one person, no mirror reflection"
        
        
        
    } ,
    {
        "image": "dataset/extracted_images/image_1767_front.png",
        "text": "front profile of the person, background contains objects, the shirt's color is different from the back, pants' color is different from the back, arms away from the body, legs slightly apart  ,  full body picture, oversized shirt, fitted pants, hair up,  one person, no mirror reflection"
        
        
        
    } ,
    {
        "image": "dataset/extracted_images/image_1772_front.png",
        "text": "front profile of the person, background contains objects, the shirt's color is different from the back, pants' color is different from the back, arms away from the body, legs slightly apart  ,  full body picture, fitted shirt, fitted pants, hair down,  one person, no mirror reflection"
        
        
        
    } ,
    {
        "image": "dataset/extracted_images/image_1772_side.png",
        "text": "side profile of the person, background contains objects, the shirt's color is different from the back, pants' color is different from the back, arms close to body,closed legs   ,  full body picture, fitted shirt, fitted pants, hair down,  one person, no mirror reflection"
        
        
        
    } ,
    {
        "image": "dataset/extracted_images/image_1767_side.png",
        "text": "side profile of the person, background contains objects, the shirt's color is different from the back, pants' color is different from the back, arms away from the body, legs slightly apart  ,  full body picture, oversized shirt, oversized pants, hair up,  one person, no mirror reflection"
        
        
        
    } ,
     {
        "image": "dataset/extracted_images/image_1776_front.png",
        "text": "front profile of the person, background contains objects, the shirt's color is different from the back, pants' color is different from the back, arms away from the body, legs slightly apart  ,  full body picture, fitted shirt, fitted pants, hair up,  one person, no mirror reflection"
        
        
        
        
    } , 
      {
        "image": "dataset/extracted_images/image_1776_side.png",
        "text": "side profile of the person, background contains objects, the shirt's color is different from the back, pants' color is different from the back, arms close to body, closed legs  ,  full body picture, fitted shirt, fitted pants, hair up,  one person, no mirror reflection"
        
        
        
        
    } ,
      {
        "image": "dataset/extracted_images/image_1779_front.png",
        "text": "front profile of the person, background contains objects, the shirt's color is different from the back, pants' color is different from the back, arms away from the body, legs slightly apart  ,  full body picture, fitted shirt, oversized pants, hair down,  one person, no mirror reflection"
        
        
        
     } , 
      {
        "image": "dataset/extracted_images/image_1779_side.png",
        "text": "side profile of the person, background contains objects, the shirt's color is different from the back, pants' color is different from the back, arms close to body, legs slightly apart  ,  full body picture, oversized shirt, oversized pants, hair down,  one person, no mirror reflection"
        
        
        
     }                                           
                  
]



# Path to save the JSON file
json_file_path = 'preprocess/dataset/annotation.json'

# Write the annotations to the JSON file
with open(json_file_path, 'w') as json_file:
    json.dump(annotations, json_file, indent=4)

print(f"Annotations saved to {json_file_path}")
