

def clean_my_list(some_list):
    '''
         Puhastab antud nimekirja elemendtide algusest ja lõpust tühikud ning reavahed.

        Args: 
            some_list (list): Nimekiri, mis sisaldab puhastamata teksti elemente (nt faili read koos \n märgiga).

        Returns:
            List: uus nimekiri, kus kõik elemendid on puhastaud liigsetest tühikustes ja reavahetustest.   

    '''

    clean_list = []

    for element in some_list:
        clean_element = element.strip()
        clean_list.append(clean_element)

    return clean_list




