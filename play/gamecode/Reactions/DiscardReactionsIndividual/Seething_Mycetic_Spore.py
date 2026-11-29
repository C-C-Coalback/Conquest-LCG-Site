async def seething_mycetic_spore(self, name, game_update_string, primary_player, secondary_player, chosen_discard, pos_discard, reaction, current_reaction):
    if chosen_discard == int(primary_player.number):
        card = primary_player.get_card_in_discard(pos_discard)
        if card.get_card_type() == "Army" and card.get_cost() < 2\
                and card.get_name() != reaction.misc_player_storage:
            primary_player.add_card_to_planet(card, reaction.misc_target_planet)
            primary_player.remove_card_from_discard(pos_discard)
            reaction.misc_counter += 1
            reaction.misc_player_storage = card.get_name()
            if reaction.misc_counter > 1:
                self.mask_jain_zar_check_reactions(primary_player, secondary_player)
                self.delete_reaction()
