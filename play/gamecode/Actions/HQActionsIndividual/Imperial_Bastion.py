async def imperial_bastion(self, name, game_update_string, primary_player, secondary_player, player_owning_card, planet_pos, unit_pos, card_chosen, card):
    if game_update_string[1] == "1":
        player_being_hit = self.p1
    else:
        player_being_hit = self.p2
    if player_being_hit.check_is_unit_at_pos(planet_pos, unit_pos):
        attachments = player_being_hit.headquarters[unit_pos].get_attachments()
        magus_card = False
        for i in range(len(attachments)):
            if attachments[i].from_magus_harid:
                magus_card = True
        if magus_card:
            self.queue_special_damage_begins_sound()
            player_being_hit.assign_damage_to_pos(planet_pos, unit_pos, 1, by_enemy_unit=False)
            self.action_cleanup()
