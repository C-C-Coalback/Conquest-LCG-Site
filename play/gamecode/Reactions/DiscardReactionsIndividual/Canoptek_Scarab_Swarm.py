async def canoptek_scarab_swarm(self, name, game_update_string, primary_player, secondary_player, chosen_discard, pos_discard, reaction, current_reaction):
    if chosen_discard == int(primary_player.number):
        card = primary_player.get_card_in_discard(pos_discard)
        if card.get_card_type() == "Army" and card.get_faction() == "Necrons":
            valid = True
            if card.get_name() == "Canoptek Scarab Swarm":
                current_pos = pos_discard + 1
                valid = False
                len_discard = len(primary_player.discard)
                while (current_pos < len_discard):
                    if primary_player.discard[current_pos] == "Canoptek Scarab Swarm":
                        valid = True
                    current_pos = current_pos + 1
            if valid:
                primary_player.return_discard_to_hand(pos_discard)
                self.delete_reaction()
