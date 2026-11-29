async def seething_mycetic_spore(self, name, game_update_string, primary_player, secondary_player, hand_pos, reaction, current_reaction):
    card = primary_player.get_card_in_hand(hand_pos)
    if card is None:
        return None
    if card.get_card_type() == "Army" and card.get_cost() < 2 and card.get_name() != reaction.misc_player_storage:
        primary_player.add_card_to_planet(card, reaction.misc_target_planet)
        primary_player.remove_card_from_hand(hand_pos)
        reaction.misc_counter += 1
        reaction.misc_player_storage = card.get_name()
        if reaction.misc_counter > 1:
            self.mask_jain_zar_check_reactions(primary_player, secondary_player)
            self.delete_reaction()
