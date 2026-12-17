async def the_orgiastic_feast(self, name, game_update_string, primary_player, secondary_player, chosen_planet):
    card_names = self.misc_target_choice.split(sep="/")
    for i in range(len(card_names)):
        if card_names[i]:
            card = self.preloaded_find_card(card_names[i])
            if primary_player.add_card_to_planet(card, chosen_planet, triggered_card_effect=True) != -1:
                last_el = primary_player.count_units_at_planet(chosen_planet) - 1
                primary_player.get_card_given_pos(chosen_planet, last_el).return_to_hand_eor = True
            else:
                primary_player.add_card_to_discard(card_names[i])
    primary_player.drammask_nane_check()
    self.action_cleanup()
