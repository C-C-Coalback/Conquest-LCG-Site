async def subject_w_808(self, name, game_update_string, primary_player, secondary_player, chosen_planet, reaction, current_reaction, num, planet_pos, unit_pos):
    if chosen_planet != self.round_number:
        card = self.preloaded_find_card(self.misc_target_choice)
        pos = primary_player.add_card_to_planet(card, chosen_planet)
        if pos != -1:
            primary_player.get_card_given_pos(chosen_planet, pos).remove_end_of_round = True
        self.delete_reaction()
