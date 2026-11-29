async def scavenging_kroot_rider(self, name, game_update_string, primary_player, secondary_player, chosen_discard, pos_discard, reaction, current_reaction):
    if not reaction.chosen_second_card:
        if chosen_discard == int(primary_player.number):
            card = primary_player.get_card_in_discard(pos_discard)
            if card.get_card_type() == "Attachment":
                if not card.planet_attachment:
                    _, planet_pos, unit_pos = self.reactions_needing_resolving[0].get_position_unit_triggering()
                    if primary_player.attach_card(card, planet_pos, unit_pos):
                        primary_player.remove_card_from_discard(pos_discard)
                        reaction.chosen_second_card = True
                        if reaction.chosen_first_card and reaction.chosen_second_card:
                            self.mask_jain_zar_check_reactions(primary_player, secondary_player)
                            self.delete_reaction()
