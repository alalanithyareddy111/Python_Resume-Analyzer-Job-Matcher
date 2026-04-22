# from parser import extract_text
from pdfplumber_extractor import PDFPlumberExtractor
from pypdf_extractor import PyPDFExtractor
from extractor import extract_skills
from normalizer import DISPLAY_NAMES
from matcher import calculate_match
import os
# import sys
def main():
    print("Welcome to resume analyzer")
    print("Enter path of your resume PDF or paste resume text (Enter ctrl+Z+ Enter to finish on Windows): ")
    try:
        user_lines=[]
        while True:
            line1=input()
            if line1=="":
                break
            user_lines.append(line1)
        user_input="\n".join(user_lines)

        if os.path.isfile(user_input):
            # text=extract_text(user_input)
            extractor = PDFPlumberExtractor()
            text = extractor.extract_text(user_input)
        else:
            text=user_input
        # print("\nExtracted Text\n")
        # print(text[:1000])
        skills=extract_skills(text)
        print("\n Extracted skills:")
        print(skills)
        print("\nEnter Job Description (press ENTER twice to finish):")
        lines = []
        while True:
            line=input()
            if line=="":
                break
            lines.append(line)
        job_text="\n".join(lines)
       
        job_skills=extract_skills(job_text)
        print(job_skills)

        score, matched, missing = calculate_match(skills, job_skills)
        print("\n Matched score:{:.2f}%".format(score))
        
        if(len(missing)!=0):
            print("\n📌 Suggested Skills to Learn:")
            for skill in missing:
                print("-", DISPLAY_NAMES.get(skill, skill))    #if skill match found return from display names else return as it is 
        else:
            print("\nCongratulations all required skills are matched!!")    

        
    

    except Exception as e:
        print("Error",e)

if __name__ =="__main__":
    main()
    