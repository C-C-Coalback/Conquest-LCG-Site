async def pathfinder_shi_ores(self, name, game_update_string, primary_player, secondary_player, player_owning_card, card_chosen, planet_pos, unit_pos, attachment_pos):
    if game_update_string[2] == primary_player.get_number():
        if planet_pos == self.action_object.position_of_actioned_card[0]:
            if unit_pos == self.action_object.position_of_actioned_card[1]:
                player_owning_card.add_card_to_discard(card_chosen.get_name())
                del player_owning_card.headquarters[unit_pos].get_attachments()[attachment_pos]
                player_owning_card.reset_aiming_reticle_in_play(planet_pos, unit_pos)
                player_owning_card.ready_given_pos(planet_pos, unit_pos)
                self.action_cleanup()
